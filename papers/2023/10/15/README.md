# Daily Research — 2023-10-15

**规范：** V3
**窗口：** 2023-10-14 ～ 2023-10-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:53:25+08:00

## 1. 结论

首批两项已完成独立 PRE。MiniGPT-v2 的任务标记消融只限于所测 VQA，Ch23 已有覆盖。Qwen 的批推理修订暴露了短行停止符扫描的坐标问题，Ch42 已补静态反例并通过独立写后。另一个条件式 SDPA 路径仅留日报；没有运行验证或加速结论。

常规 arXiv 公告不在当窗。ICLR 当批 7,303 条 Active Submissions 中，原主题索引仍是 81 个题名，另有 10 个相邻日报触发的具名论坛匹配。全日 26 个家族：首批 2 项、会场 5 项已读到可用于当批判断的正文、19 项因附件确认或版本差异暂缓。GPT4RoI 仍只记录新增评估，不重收 7 月的机制。

COMM 确版显示：CLIP 多层融合的平均指代表达理解准确率从 47.3 升到 70.0，但 Flickr30k 图像描述反退；双主干 COMM 的定位均分也未超过 DINOv2 单主干多层融合。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#producer-层与-consumer-层必须配对选择)已有视觉读层、连接器和消费者分项验收的边界，不改书。全日作者稿交独立复核；外部保留按 §5 定点重开，不作为正面结论。

## 2. 来源覆盖

[首批原件](../_sources/daily-20231015/DISCOVERY.md)、[ICLR 当批索引与历史附件](../_sources/daily-20231015/ICLR_2024.md)、[每日机构核查与恢复条件](../_sources/daily-20231015/INSTITUTIONS.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 实读 [10-19 Research 快照](https://web.archive.org/web/20231019112511id_/http://openai.com/research)首屏 20 条、首条 10-03；10-19 DALL·E 3 产品项在窗外 | 已检查 | 仅限历史 Research 索引 |
| SRC-ANTHROPIC | 实读 [10-12 Research 快照](https://web.archive.org/web/20231012153844id_/http://www.anthropic.com/research)、主站及相邻的 [10-17 Collective Constitutional AI](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input) | 已检查 | 只限已读取的研究目录和日期原件，不宣称旧站全量 |
| SRC-GOOGLE-AI | [DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)的日期从 10-18 跳至 10-09；Google Pubs 前置捕获及博客回放查到停止点；会场中的 SPLICE 和 PaLI-3 各按唯一家族列一次 | 受阻 | Research/Pubs 的同期完整日期页未恢复，不影响 ICLR 已取得的两项会场回执 |
| SRC-META-AI | 实读 [10-16 FAIR 历史策展页](https://web.archive.org/web/20231016175912id_/http://ai.meta.com/research/)；MiniGPT-v2 的 Meta 合作稿已核定唯一家族 | 受阻 | 博客回放失败；策展层不是按日期完整研究目录 |
| SRC-QWEN | Qwen/Qwen-VL 正式 Git 历史窗口终点；核 [Qwen 官方主分支示例](https://github.com/QwenLM/Qwen/commit/78352b5a795d1eaedb3babd738d79daa75e7791a)、[7B-Chat 托管差异](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/33ae36bb2bf75db21f0d43964ec814617c1329b0)、其父版和 [NEWS](https://github.com/QwenLM/Qwen#news) | 已检查 | Git 历史与事件交叉核验；尚不外推其它托管模型档位 |
| SRC-DEEPSEEK | [官方组织](https://api.github.com/orgs/deepseek-ai)10-18 建立，DeepSeek-Coder 窗内 Git 历史无提交；官网近邻捕获 11-07 | 受阻 | 需同日旧官网/第一方技术原件，组织后建不证明团队没有研究 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)与 [官网仓](https://github.com/MoonshotAI/MoonshotAI.github.io)窗口查询，官网仓 10-23 init；当前博客快照太晚，旧站近邻 12-10 | 受阻 | 10-09 产品线索不覆盖 10-14 历史技术发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复后重开，不记零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 ChatGLM2/3 现存分支，后两仓本窗无提交 | 受阻 | 需同期 Research 或原始技术发布，现代索引非历史目录 |
| SRC-BYTEDANCE-SEED | [研究目录](https://seed.bytedance.com/en/public_papers)、博客和 GitHub 已查；团队成立于 2023，但当前目录/组织无法覆盖该日 | 受阻 | 需同期豆包/Seed 首方目录或可定日技术正文 |
| SRC-BAIDU-ERNIE | 查[技术博客](https://ernie.baidu.com/blog/zh/)和 Paddle ERNIE 窗口 Git 历史（无提交）；[百度 10-17 公告](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)是窗外 | 受阻 | 需文心 2023-10-14 技术目录或可定日原件 |
| SRC-XIAOMI-MIMO | 小米[官方 2025Q1 披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记首款 MiMo 为 2025 年 4 月 | 不适用 | 仅指注册的 MiMo 来源 |
| SRC-MINIMAX | 双语博客、组织、Agent 技术入口均已实开；[发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=267)给出 11 月 Speech-01，非当日目录 | 受阻 | 缺 10-14 官方技术发布或同期研究目录 |
| SRC-ARXIV | [同期日程](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、10-14 的 cs.AI/cs.CL/cs.CV 快照与当窗 DataCite | 已检查 | 12 类共用公告时隙；未声称逐类快照齐全，DataCite 不覆盖旧 DOI 的替换 |
| SRC-OPENREVIEW | 实取 [ICLR 官方题名索引](https://proceedings.iclr.cc/paper_files/paper/2024)、[当期 OpenReview API 导出](https://github.com/ranpox/iclr2024-openreview-submissions/releases/download/v0.1/raw_paperlist.json)和[同期官方会场](https://web.archive.org/web/20231013183511id_/https://openreview.net/group?id=ICLR.cc%2F2024%2FConference)；限定 10-14 公开，81 个主题题名逐 ID 归类，另核 [10 条相邻日报精确反查](../_sources/daily-20231015/ICLR_2024.md#相邻日报精确题名反查) | 受阻 | 题录和题摘不等精确附件；[具名外部保留](../_sources/daily-20231015/ICLR_2024.md#受限材料和定点续做)不作为性能证据或完整覆盖声明 |
| 表外：[Vision-CAIR MiniGPT-v2](https://github.com/Vision-CAIR/MiniGPT-4/pull/373) | 10-13 UTC 的公开 PR 与主分支 PushEvent；核同 SHA 作者原稿、代码树和后续 arXiv 日期 | 已检查 | 未运行代码；不将后发训练/评估代码计入本事件 |
| 表外：[Speechless 合并模型](https://huggingface.co/uukuguy/speechless-mistral-dolphin-orca-platypus-samantha-7b) | 作者日期行与固定权重提交、该提交的发布说明 | 已检查 | 10-13 已有本次对象；10-14 标签未见新机制或新对照 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniGPT-v2 作者确版](https://github.com/Vision-CAIR/MiniGPT-4/blob/bf36d7fb89f966e92fdd46a4d7a59c8dfaf461b4/MiniGPTv2.pdf) | 2023-10-14 | 同一图文模型用显式任务标记区分问答、描述和几何输出；可比较共同解码器是否仍需明确输出契约。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享词表条件索引与几何输出) 的共享词表与统一载体的输出边界 |
| [Qwen-7B-Chat 批推理修订](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/33ae36bb2bf75db21f0d43964ec814617c1329b0) | 2023-10-14 | 批形状、逐请求停止位置与 attention 后端不能共用一个长度/兼容性假设；同日配对示例纠错与实现分支。2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-REQUEST-LIFECYCLE` [Ch42 Streaming](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#streaming-与完成) 停止段后新增裁左 padding 的坐标算例，独立写后已通过 |
| [ChunkAttention 匿名稿](https://openreview.net/pdf?id=9k27IITeAZ#page=1) | 2023-10-14 | 共享前缀不止节约驻留：按共享 chunk 跨 query 读取，再按序列计算私有尾部并合并统计。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 的分段统计与共享加载](../../../../books/part-05-inference-system/47-pagedattention.md#shared-prefix-与-private-suffix-可以使用不同页粒度) |
| [BurstAttention 匿名稿](https://openreview.net/pdf?id=qDKTMjoFbC#page=1) | 2023-10-14 | Context Parallel 的环传与 online softmax 聚合消除跨轮大中间量，并用设备内分块改善存储访问。2 + 2 + 2 = 6 | 受阻 | 暂缓：需绑定当批附件；核 `TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) 的已有通信边界与具体重叠差异 |
| [SPLICE 匿名稿](https://openreview.net/pdf?id=PN0SuVRMxa#page=1) | 2023-10-14 | 以检索决定训练样本的同窗共现，而非仅为填满长度做 packing；等训练量对照测相关证据回读。2 + 2 + 2 = 6 | 受阻 | 暂缓：需绑定当批附件；`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#tokenizer切分与-packing-的边界)已有按依赖构造训练窗 |
| [KVTQ 匿名稿](https://openreview.net/pdf?id=eZAlb8fX5y#page=9) | 2023-10-14 | 分开 K/V 压缩敏感度、三值编码下限与硬件真正可兑现的速度；作者反而建议 GPU 采用另一配置。2 + 2 + 2 = 6 | 受阻 | 暂缓：需绑定当批附件；核 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion) 的已有精度和代价分离 |
| [Fast Multipole Attention 匿名稿](https://openreview.net/pdf?id=nkUQPOwYy0#page=1) | 2023-10-14 | 近距离保高分辨率、远距离读学习出的分层表示；区分全局可达与逐 token 精确 Attention。2 + 2 + 2 = 6 | 受阻 | 暂缓：补当批附件版本；核 `MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#local-与-global-attention-是互补算子不只是精度成本折中) 是否已有近远分辨率的取舍 |
| [LooGLE 匿名稿](https://openreview.net/pdf?id=rtzUW1FU3H#page=1) | 2023-10-14 | 以证据必须跨段为切片，反驳把短证据查找成绩或最大窗长当作长依赖能力。2 + 2 + 2 = 6 | 受阻 | 暂缓：当批和可读版的人口不同；核 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) 与 Ch22 的分工 |
| [CompWoB 匿名稿](https://openreview.net/pdf?id=CkrqCY0GhW#page=1) | 2023-10-14 | 在模拟环境分测原子成功、组合成功和叙述顺序，暴露原子任务高分不能批准多步组合。2 + 2 + 2 = 6 | 受阻 | 暂缓：当批附件未恢复；`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估对象有四个层次) 已引晚版同类对照，不重写 |
| [Game LLM 匿名稿](https://openreview.net/pdf?id=DnkCvB8iXR#page=1) | 2023-10-14 | 家务搬运模拟把语言目标转成有界收益提案，另由规划器选择动作，可与直接选动作区分。2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模拟任务的小幅对照不足以改变 `AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#拓扑的执行合同成员工作视图与交接) 的分工或批准实机 |
| [Dynamics of Instruction Tuning 当批匿名稿](https://openreview.net/pdf/af0e7d6cb72a977f41bfd722f37a783a0f42e7dd.pdf#page=1) | 2023-10-14 | 数据量、来源、模型规模应按能力切片看曲线，固定总分或固定演示数不能回答 SFT 在哪些行为已饱和。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 的数量边界与能力评估](../../../../books/part-04-training-system/29-sft.md#为什么少量高质量数据也可能有效) |
| [S4++ 当批匿名稿](https://openreview.net/pdf/ff5f3e36f78ba903c31491f264614bcf592fa98c.pdf#page=1) | 2023-10-14 | 分开有状态的长距传播和显式交互；同一对照在语言建模与长距任务上并不同时受益。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 的混合状态分工](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [LAVO 匿名稿](https://openreview.net/pdf?id=Rn3qJGOitY#page=1) | 2023-10-14 | 固定大小的正交记忆承载远历史，局部路径另保细节；有限长度优势不等于短序列加速。2 + 1 + 2 = 5 | 受阻 | 暂缓：恢复原附件；`MODEL-LONG-CONTEXT` Ch22 已有压缩历史与细粒度读取分工 |
| [M4LE 匿名稿](https://openreview.net/pdf?id=IkIqzDI7ie#page=1) | 2023-10-14 | 同一长度区间分开显式位置、隐式相关性、单段、多段与全局任务，避免用长度代理能力。2 + 2 + 2 = 6 | 受阻 | 暂缓：11 月编译的匿名稿不代当批；`PLATFORM-EVALUATION-SYSTEM` Ch66 核切片与证据归因 |
| [HybridRAG 匿名稿](https://openreview.net/pdf?id=LajkZlgD83#page=1) | 2023-10-14 | 云端异步更新检索记忆，端侧先用可用快照生成；有效性、时效与请求关键路径须分验。2 + 2 + 2 = 6 | 受阻 | 暂缓：原附件待取；`AGENT-RAG` Ch76 管记忆和消费者，Ch66 管参考答案与分段归因 |
| [PaLI-3 当批论坛](https://openreview.net/forum?id=JpyWPfzu0b) | 2023-10-14 | 视觉编码器的分类探针排序不能代理 VLM 的场景文字或定位，应固定下游训练设置分验。2 + 2 + 2 = 6 | 受阻 | 暂缓：已读匿名补充件，待恢复当批主 PDF；`MULTIMODAL-REPRESENTATION` Ch23 管视觉表示和输出解释 |
| [DSnoT 当批论坛](https://openreview.net/forum?id=1ndDmZdT4g) | 2023-10-14 | 冻结原权重值，只在稀疏预算内交换删留位置，用校准重构约束掩码，不把“不反传”当作无成本。2 + 2 + 2 = 6 | 受阻 | 暂缓：需要当批 PDF 约束比较；`TRAIN-PRETRAINING` Ch28 管支集形成，Ch49 只管制品执行 |
| [GPT4RoI 当批评估修订](https://openreview.net/forum?id=DzxaRFVsgC) | 2023-10-14 | 重要修订：区域引用机制不变，新增公开的多区域 VCR 定量评估主张；不能用此前的定性展示替代按指定区域给答案和理由的联合验收。不重复评分 | 受阻 | 暂缓：恢复当批原表；`MULTIMODAL-REPRESENTATION` Ch23 已区分区域条件、语言关系推断和几何输出，不由题摘数字写入 |
| [Consensus Game 当批论坛](https://openreview.net/forum?id=n9xeGcI4Yg) | 2023-10-14 | 将同一 LM 的自由生成与候选判别拆成两种信号，再以平衡式重排调和；应独立验候选召回与裁决。2 + 2 + 2 = 6 | 受阻 | 暂缓：固定附件待取；`MODEL-SAMPLING` Ch20 管候选与选择 |
| [Circuit Component Reuse 当批论坛](https://openreview.net/forum?id=fpoAYV6Wsk) | 2023-10-14 | 任务间头部重叠只是线索；配对干预及预测到的下游效果才约束复用判断。2 + 1 + 2 = 5 | 受阻 | 暂缓：待核固定附件与干预对照；`WORLDVIEW-REPRESENTATION` Ch5 管表示干预与迁移证据 |
| [CompA 当批论坛](https://openreview.net/forum?id=86NGO8qeWs) | 2023-10-14 | 同声事件的配对用顺序/属性反转检验音文配准，填补只看分类或检索均分的盲区。2 + 2 + 2 = 6 | 受阻 | 暂缓：待核当批样本和损失消融；`PLATFORM-EVALUATION-SYSTEM` Ch66 管配对验收，Ch23 管对齐 |
| [Goodhart RL 当批论坛](https://openreview.net/forum?id=5o9G4XF1LI) | 2023-10-14 | 代理奖励与目标收益分开，比较继续优化、早停和目标不确定下的保守训练。2 + 2 + 2 = 6 | 受阻 | 暂缓：原附件未取，不能推出停点保证；`TRAIN-RLHF` Ch31 管代理及外部验收 |
| [EHI 当批论坛](https://openreview.net/forum?id=ESq3U7z6FD) | 2023-10-14 | 将双塔表示与树形 ANN 索引共同学习，而不是固定点向量后再独立构建索引。2 + 2 + 2 = 6 | 受阻 | 暂缓：当批索引/预算比较未绑定；`AGENT-RAG` Ch76 管表示与索引交接 |
| [ChatKBQA 当批论坛](https://openreview.net/forum?id=tqhAA26vXE) | 2023-10-14 | 先提出逻辑式，后用检索绑定实体和关系；能运行的查询不等答对。2 + 1 + 2 = 5 | 受阻 | 暂缓：当批逻辑式/链接对照待取；`AGENT-RAG` Ch76 管绑定和事实证据 |
| [Search-Adaptor 当批论坛](https://openreview.net/forum?id=t4HiVGGzML) | 2023-10-14 | 在冻结的文本向量接口外适配领域检索，API 不重训不等原索引可直接沿用。2 + 2 + 2 = 6 | 受阻 | 暂缓：恢复当批附件核共享与分别适配；`AGENT-RAG` Ch76 管查询/建库相容性 |
| [CLIP/DINO（COMM）当批论坛](https://openreview.net/forum?id=syoLhUJmth) | 2023-10-14 | 不把末层设为默认最优：分选视觉生产者、读层及连接器；同一对照中定位与图像描述可以反向变化。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 的 producer/consumer 配对与分项验收](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#producer-层与-consumer-层必须配对选择) |

## 4. 证据与知识整合

### [MiniGPT-v2 作者确版](https://github.com/Vision-CAIR/MiniGPT-4/blob/bf36d7fb89f966e92fdd46a4d7a59c8dfaf461b4/MiniGPTv2.pdf)

**准入依据。** GitHub [PR #373](https://github.com/Vision-CAIR/MiniGPT-4/pull/373) 与 GH Archive 确认 10-13 20:51 UTC 公开合并并推送；固定 SHA 同时具有正文和 v2 模型/演示接口，推送父树没有 PDF。北京归属 10-14；[arXiv v1](https://arxiv.org/abs/2310.09478v1) 的 10-14 字段是提交，不是 arXiv 的公开。作者 PDF 和 arXiv v1 不是同一文件字节，本项只拿前者作直接证据。暂不声称全球最早秒或训练/评估代码当天齐备。

**续查补证（不替换原审阅）。** [ICLR 当批原始记录](../_sources/daily-20231015/ICLR_2024.md#有原件的早稿或重复)将 [nKvGCUoiuW](https://openreview.net/forum?id=nKvGCUoiuW) 的公开字段定在 10-13 16:17:52.796Z，同为北京时间 10-14，早于已核的作者仓 push；一稿一家族，原作者 PDF 的证据独立保留，日期不变。

**条件和反侧。** 作者稿 §3.1–3.3 / Table 1 区分图像特征、输入任务标记和文字指令；定位输出是需要解释的四个归一化整数，不是有几何保证的普通文本。§4 / Table 5 比较有无标记，在各 4×A100、24 小时和相同训练步数下，六项 VQA 的报告均值 49.8 对 48.6，差 1.2 个百分点。VQA 采用自由生成后的答案匹配（非固定答案池选择）；这张消融没有给定位精度、格式可靠性、新任务迁移或延迟提供对应的独立因果证据。Table 4 的定位仍有专用模型占优，不用跨模型结果为标记作单一因果背书。冻结视觉主干、训练投影和 LLaMA-2 Chat 上的 LoRA 为作者设置；不声称权重复现或它是无成本路由。

**Books 已有覆盖。** 主对话非作者 PRE 实读 Ch23 的[共享词表与几何输出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享词表条件索引与几何输出)及[统一载体与输出语义](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一像素载体不统一输出语义)，确认已经分设输出类型、解释协议和验收。相邻 Ch24 管生成路径与提交，不拥有输出坐标语义。作者固定 PDF §3 与 Table 5、20Z GitHub 事件均已由主对话核对；消融作为受限早期对照，不改 Ch23。

### [Qwen-7B-Chat 批推理修订](https://huggingface.co/Qwen/Qwen-7B-Chat/commit/33ae36bb2bf75db21f0d43964ec814617c1329b0)

**准入依据。** [GitHub 示例 78352b5](https://github.com/QwenLM/Qwen/commit/78352b5a795d1eaedb3babd738d79daa75e7791a)有 10-14 13:36:58Z 公开主分支 push，[托管仓历史](https://huggingface.co/Qwen/Qwen-7B-Chat/commits/main)给出后端改动 13:37:53Z，同落北京 10-14。按一次制品/示例修订处理，不重收 Qwen 原论文或预训练模型。

**实现差异与边界。** 示例先去掉左 padding，再传未 padding 的 prompt 长度给 [ChatML 后处理](https://huggingface.co/Qwen/Qwen-7B-Chat/blob/33ae36bb2bf75db21f0d43964ec814617c1329b0/qwen_generation_utils.py#L225)。静态算例：批宽 6、短行实长 3，裁左 padding 后输出在索引 3 开始。若索引 4 是停止符，旧的 6 起点会跳过它，新值 3 能扫描到。示例同时不再显式传 stop IDs，而固定制品的 generation config 没配同字段，因而不能把文本正确截断写成模型也已早停。模型仓的旧 attention 分支用本地实现；新版本在未走原 Flash 路径、未量化 KV 且 PyTorch 主版本至少 2 时，把按 KV/Q 长度截取的因果 mask 与可选 padding mask 交给 SDPA，且该分支不产生 attention weights；原 Flash 的 unpad/repad 也增加批大小条件。不是新的 Attention 数学，不代表任意 padding、设备、量化配置都等价。README 的 40% 数字在父版本已有；本次没有侧对照，也没有运行模型、量化或吞吐压测。

**Books 整合。** 主对话非作者 PRE 查了 13Z GitHub 事件、固定 Git/HF 差异、`_decode_chatml` 第 225–254 行和 generation config，并确认 [Ch42 Streaming](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#streaming-与完成)、[Ch43 padding](../../../../books/part-05-inference-system/43-prefill.md) 和 [Ch44 结束条件](../../../../books/part-05-inference-system/44-decode.md#decode-的结束条件)没有这个坐标反例。作者只在 Ch42 的停止段之后、完成/回收段之前写入三句。主对话写后重新读取[原始补丁](https://github.com/QwenLM/Qwen/commit/78352b5a795d1eaedb3babd738d79daa75e7791a.patch)、[固定后处理实现](https://huggingface.co/Qwen/Qwen-7B-Chat/blob/33ae36bb2bf75db21f0d43964ec814617c1329b0/qwen_generation_utils.py#L225)及实际保存的新增段和直接两侧：宽 6、实长 3 时，切过左 padding 后仍从 6 起扫会漏索引 4 的标记；需分别验证生成早停与客户端截断。实稿未从示例推出 SDPA、时延或早停保证。写后通过，只限此段。

### [ChunkAttention 匿名稿](https://openreview.net/pdf?id=9k27IITeAZ#page=1)

当批 note 的附件路径与 [历史论坛](https://web.archive.org/web/20240413173208id_/https://openreview.net/forum?id=9k27IITeAZ)一致，另已取回 [10-14 19:54:20Z 的匿名 PDF 回放](https://web.archive.org/web/20231014195420id_/https://openreview.net/pdf?id=9k27IITeAZ)并核正文（归属仍由当批 note 确定），不借 [后来 arXiv](https://arxiv.org/abs/2402.15220)补数字。§3.1–3.3/Alg.1–2 先把共享前缀放到 chunk tree；共享组按 chunk 把多条序列的 Q 批在一起，序列自身再吃不共享尾块并用自己的 max、normalizer、加权和合并。跨请求复用的是合法 KV 的读取，不是任意两个 Q 的归一化结果；中间输出驻留/归约可能抵消短共享的收益。§5/Fig.3–5 是 attention kernel 对照，FP16、A100 80G、batch 32、chunk 64、8192 个共享 token 下作者给出约 3 倍对当时 PagedAttention；短共享接近，阈值依硬件而变，不是服务 SLO、TTFT 或权限保证。Ch47 已有共享 K/V 加载、逐 query 累计统计与低共享回退，本案补早期受限证据，无写入。

### [BurstAttention 匿名稿](https://openreview.net/pdf?id=qDKTMjoFbC#page=1)

当批题摘及匿名稿 §3.3–3.4 将通信和聚合分开：跨 rank 轮转 KV、每个本地 Q 持有自己的在线 softmax 累计，设备内分块和收发/计算重叠分别承担访存与通信压力；不是只改 TP 维度。§5.2–5.3/Fig.2–3 的 LLaMA 批大小 1 对照区分 TTFT、训练时间和显存；去 LAO 后训练性能趋势更接近 RingAttention/TP，不能把全部收益归因于少发字节，也不把 8/32×A100 用同一个倍率概括。Ch37 已有 CP 通信和负载不均边界，待核本案的通信重叠和中间态差异。匿名稿直读成功，但当批固定附件路由未取到，不用后期 arXiv 补字节或放行 Books。

### [SPLICE 匿名稿](https://openreview.net/pdf?id=PN0SuVRMxa#page=1)

§2/Alg.1 用离线检索把相关文档放进同一个因果训练窗口，比较的是共现关系，不是仅省 padding。§3/Table 1 的 270M 模型对普通 packing 和仓内拼接，BM25 与密集检索不总相同；§4 的 3B 对照用 32K 窗、同 5.4B tokens / 21k steps，其中前段 key 在部分合成字典更容易回读，近尾的两臂可同达 100%；不是所有长文本任务都提高。Ch27 现有同窗依赖和边界主体，检索/近重复与独立任务收益需分别核。匿名稿附于同 forum，但当批固定附件未恢复，不把后来的 2312.17296 或 AAAI 数字用于此次判断。

### [KVTQ 匿名稿](https://openreview.net/pdf?id=eZAlb8fX5y#page=9)

§3.4/§4.1–4.3 用 OPT/LLaMA 的 WikiText-2 perplexity 与 FP16、静态 4-bit、细粒度 K4/V4 对比，再分 K 和 V 的敏感度。三值编码把理论乘法与设备物理格式分开；作者明确表示依赖定制 ASIC 才可兑现所述硬件优势，且认为 GPU 上 K4/V4 更合适。没有可核定制板上的端到端延迟/吞吐，不能从压缩倍率、PPL 或三值计算直接推净加速。Ch45 已有 K/V 不同量化轴和等 batch/等 SLO 的分离；当批原附件与可读匿名稿尚未字节绑定，保留边界、不写入。

### [Fast Multipole Attention 匿名稿](https://openreview.net/pdf?id=nkUQPOwYy0#page=1)

当批 note 给出多层分组；可读匿名稿 §3、§4/Tables 1–2/Fig.2 区分原分辨率局部交互和学习表示的远距离交互，query 是否下采样改变复杂度；远处“可达”不等于保留每个 token 的精确交互。6 层、隐藏维 768、12 heads 的 enwik8 字符级和 Wikitext-103 掩码实验显示受测近似间的显存/准确率取舍，full attention 仍可更准确；full attention 在较长序列还改变 microbatch/梯度累积。Fig.2 不等完整 LLM serving。Ch22 已有 local/global 分工，待核早稿能否为分辨率选择提供独立证据；当批固定附件仍未取到。

### [LooGLE 匿名稿](https://openreview.net/pdf?id=rtzUW1FU3H#page=1)

当批 note 强调单局部 span 不够与必须跨多个位置整合的区别。可读匿名稿 §3.2 / Tables 3–4 把短 QA、人工长依赖问答、时间排序/计算分开；作者观察检索更利于短 QA，不能用召回或窗口增长自动推导组合答案正确。可见文档长度与任务真正需要的证据并非同一维度。note 摘要称人工读 145 篇，可读匿名稿称 140，且 [历史论坛附件已换](https://web.archive.org/web/20240412051554id_/https://openreview.net/forum?id=rtzUW1FU3H)；不采用有争议的人口与各模型分数，不把评判模型或较新语料当作独立真值/无泄漏。Ch66 管切片与评判人群，Ch22 已把可容纳长度与有效利用率分开。

### [CompWoB 匿名稿](https://openreview.net/pdf?id=CkrqCY0GhW#page=1)

当批题摘及可读匿名稿 §4–6 / Fig.2–3 用合成网页任务隔离原子、组合与逆序表述。题摘列 50 个组合任务，prompted 组从基础任务 94.0% 到组合 24.9%；finetuned/transfer 组从 85.4% 到 54.8%，不把两组差归因成单一训练因素。可读稿进一步把文字呈现顺序与要求的实际执行顺序分开，但历史论坛显示附件已换，不把可读稿额外变体的数字签成首版，不外推真实站点或自动执行安全。[Ch66 已有同家族后版的同一验证](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评估对象有四个层次)，无需据当前日抢占任何书稿段。

### [Game LLM 匿名稿](https://openreview.net/pdf?id=DnkCvB8iXR#page=1)

[历史论坛](https://web.archive.org/web/20240415013427id_/https://openreview.net/forum?id=DnkCvB8iXR)仍列与当批 note 相同的附件指针和公开字段；另实取 [12-08 匿名 PDF](https://web.archive.org/web/20231208115351id_/https://openreview.net/pdf?id=DnkCvB8iXR)核正文。只审 §4.3 的家务搬运模拟：同样的可用行动集合，语言模型一支直接提动作，另一支提收益交给规划器选；Table 2 搬运率 0.64 对 0.67，对照没有独立手写策略/置信区间，门槛只是该模拟局部结果。把目标提案与动作选择分开可以验收，但既不证明提案权应等于授权，也不批准真实机器人调用。Ch82 已把交接和执行资格分开，本项只留此有限任务证据。

### [Dynamics of Instruction Tuning 当批匿名稿](https://openreview.net/pdf/af0e7d6cb72a977f41bfd722f37a783a0f42e7dd.pdf#page=1)

读到当批 note 指向的同一固定路径；主对话另实取 [04-16 匿名 PDF](https://web.archive.org/web/20240416072246id_/https://openreview.net/pdf?id=Mm3TSPRUKc)和[同日论坛](https://web.archive.org/web/20240416102318id_/https://openreview.net/forum?id=Mm3TSPRUKc)，核对指针相符。未用 [10-30 后到版](https://arxiv.org/abs/2310.19651v1)替换。§3、§4/Figs.2–4 使用 7B 至 33B 范围与约 40k 人工整理中文指令，比较数量、模型大小与数据构造；例如创作切片对规模扩大出现较早的边际饱和，逻辑推理切片在所测尺寸间的量级变化和对数据量的响应不同。§5/Table 2 把人工与合成数据用不同构造流程比较，题目分布/参考与评分（封闭题、开放题半自动评价）并非同一个量纲；不能从某条曲线推出通用样本预算、某模型能力或合成示教始终较差。Ch29 的训练支持范围与分别验收能力已承载这个选择，不提共享改写。

### [S4++ 当批匿名稿](https://openreview.net/pdf/ff5f3e36f78ba903c31491f264614bcf592fa98c.pdf#page=1)

当批 `bdnw4qjfH9` 指向同一固定路径。§3.1 给 S4+ 加由邻近输入调节的状态记忆；§3.3 的 S4++ 保留状态支路，另用原输入与状态输出做 cross-attention，再门控合并。§4.1/Table 2 的 WikiText-103 是 512 长度、50,000 步、作者所述 4×A800 实验；S4/S4+/S4++ 的测试 PPL 为 40.02/38.62/25.31，参数量 45.69/48.57/49.85M，不能当作完全等参消融。§4.3/Table 4 的 LRA 五项均分反而是 S4+ 78.37、S4++ 78.31，子项有升有降；这一差额不发放跨任务优势、长窗因果等价或线上净速度。Ch22 已拆出状态传播和显式回读及其双路运行费用，本项不提写入。

### [LAVO 匿名稿](https://openreview.net/pdf?id=Rn3qJGOitY#page=1)

当批题摘支持固定大小正交记忆与近端细节分责。匿名回放 §3、§4.2/Table 2 和 §4.3 对比 PG-19 的 8192 训练窗与外推测试；带 RoPE 的 FlashAttention 是有意义的独立对照，不能只和无位置改造支比较。较短序列的作者实现仍落后于 FlashAttention；不把复杂度、单卡外推或汇总占用当作服务收益。[Ch22](../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量)已经拆开可更新状态容量和逐项精确召回。回放文件显示 9 月编译，不能以编译时间证明当时公开或绑定当批的固定附件，正文数字不采用。

### [M4LE 匿名稿](https://openreview.net/pdf?id=IkIqzDI7ie#page=1)

当批题摘先按证据位置可见与否和证据数量分能力。可读稿 §3.3/表 2 用带编号的拼接段落、任务指令和示范构造长度区间；要求“第 II 段”与按语义找证据不是相同难度，多段检索与全局生成的 Acc/F1/ROUGE 也不能直接合成同尺度。其同源段落拼接不能代表自然长依赖，且回放文件是 11 月编译；不引用其数值为当批。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)负责所测分布与指标绑定，Ch22 的窗口能力不能由此自动签发。

### [HybridRAG 匿名稿](https://openreview.net/pdf?id=LajkZlgD83#page=1)

当批题摘给出云端检索与写记忆、端侧读快照继续补全的异步接口。可读稿 §3、§4.1–4.2/Table 2/Fig.3 将本地模型推理和远端生成记忆分开计时，受测端侧配置是两档 OPT、K80 或无 GPU 的笔记本、输出上限 15 token。质量表对 vanilla、RAG 等按不同可见记忆重生成 GPT-3 参考答案，不能当同一固定标签下的净收益；异步不免过期、断连及云端花费。[Ch76](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实)区分衍生表示与事实，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因)要求冻结上下文来源、生成配置和计时范围。历史论坛同指针但固定 PDF 未打开，先不签正文结果或 Books 扩写。

### [PaLI-3 当批论坛](https://openreview.net/forum?id=JpyWPfzu0b)

原始 note 的 `odate` 是 10-13 16:17:52.796Z；[arXiv v1](https://arxiv.org/abs/2310.09199v1) 的 10-13 15:45:19Z 是提交，同 DOI 10-16 01:24:00Z 登记，不另算首发。[同 ID 匿名补充件](https://openreview.net/attachment?id=JpyWPfzu0b&name=supplementary_material#page=1) §3.1、§4.1/Table 1 给出 2B SigLIP 视觉编码器与 3B UL2 的接口，并在同一 PaLI 方案、224×224、Stage 1 缩至完整计划 20% 下比较。G/14 用 SigLIP 的线性探针降 2.5 点，但 TextVQA 加 18.7 点、RefCOCO val mIoU 加 15.1 点；JFT 分类与 WebLI 对比预训练同时换了数据和目标，不把差额全归给损失函数，更不把白盒探针或 5B 参数量当服务速度证据。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享词表条件索引与几何输出)已有坐标读出与验收分责；预训练比较是否值得采用只在主附件恢复后再判，不用 arXiv v1 补当批主表。

### [DSnoT 当批论坛](https://openreview.net/forum?id=1ndDmZdT4g)

原始 note 的 `odate` 同为 10-13 16:17:52.796Z；[arXiv v1](https://arxiv.org/abs/2310.08915v1) 的 10-13 07:38:52Z 是提交，同 DOI 10-16 01:12:08Z 登记。原题摘使用 `DSNT`，明确是既有稀疏 LLM 的剪除/恢复迭代：保持原值、不反传，用相对 dense 的重构误差及校准输入上的波动选择支集。题摘列 70% 稀疏 LLaMA-7B 对 Wanda 的 PPL 差 26.79，仅记为当批作者自报；原 PDF 不可读，尚不能核校准样本、评测条件或代价，更不从 PPL 或非零数推断实际加速。[Ch28](../../../../books/part-04-training-system/28-pretraining.md)已有 mask 与权重训练分责，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel)只承担稀疏布局与实际 kernel 资格。正式终稿不代当批，不提写入。

### [GPT4RoI 当批评估修订](https://openreview.net/forum?id=DzxaRFVsgC)

当批 note `odate=2023-10-13T16:17:52.796Z`。实取 7 月[原始 v1 PDF](https://arxiv.org/pdf/2307.03601v1)与 10 月 [v2 PDF](https://arxiv.org/pdf/2307.03601v2)：v1 已有把区域特征插入语言序列与多区域示例，未见 v2 §5.3/Table 6 的 VCR 比较。10 月当批题摘新增 VCR 81.6% 对 75.6% 的自报比较；v2 和可读匿名别名将 81.6% 绑定到 13B 的测试联合项（答案与理由均正确）。这不证明自由生成的多区域能力、原框召回或几何正确性，也不能把未控参数量与额外区域条件的差异归因给区域注入。v2 提交 10-13 03:25:34Z 不给公开时间；原附件 `43e9ebc…` 暂不可读，[2024-03-01 论坛](https://web.archive.org/web/20240301074104id_/https://openreview.net/forum?id=DzxaRFVsgC)改用 `30c5b0af…`，仅把当批题摘用作新增比较信号，不拿晚稿验收原表。恢复后按模型、给定框与任务分项核数字；[Ch23 区域标识与多种输出消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#区域标识与多种输出消费者)为唯一候选 owner，本次不写入。

### [Consensus Game 当批论坛](https://openreview.net/forum?id=n9xeGcI4Yg)

当批题摘把生成器提候选和判别器给候选打分建成同一信号游戏的两个角色，再近似求平衡重排。重排不能补回没有进入候选的答案，也不能把两种模式的共识当作独立真值。[Ch20](../../../../books/part-02-model/20-sampling.md#从候选集合到选择状态)管候选选择；原附件待恢复，同预算、额外模型调用和跨模型比较均未签。

### [Circuit Component Reuse 当批论坛](https://openreview.net/forum?id=fpoAYV6Wsk)

当批题摘用 GPT-2 的间接对象识别与彩色物件任务比较组件重叠，再观察干预后下游变化是否符合预先的解释。两个人工任务共用路径不证明更广泛功能或唯一电路。待原附件核模型、路径集合定义、干预对照及原正确切片；[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#干预表示先声明几何与行为预算)已有干预不等全任务因果的边界，不从终稿搬数字。

### [CompA 当批论坛](https://openreview.net/forum?id=86NGO8qeWs)

题摘已经明确同一组声事件重排或改属性，配对测模型能不能把正确描述配给音频；模型还引入组合负例与模块化对比训练，不能先把差额归到任一项。待原稿分辨配对构造、人审和消融，不用终稿分数作为当批。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#matched-counterfactual-必须保持任务界面detector-零命中只能形成下界)管反事实评估人口，Ch23 管音文对齐。

### [Goodhart RL 当批论坛](https://openreview.net/forum?id=5o9G4XF1LI)

题摘说明在研究设定中用代理继续优化可能伤害参考目标，作者提出停止规则与目标不确定时的保守训练。该论点不批准实践中直接观察未知真实奖励，也不保证所有环境都存在可识别的最优停点。档案论坛指针相同但正文仍缺，只保留代理和独立验收的分责，定位 [Ch31](../../../../books/part-04-training-system/31-rlhf.md#reward-hacking-与-goodharts-law)；不从终稿移入理论结论。

### [EHI 当批论坛](https://openreview.net/forum?id=ESq3U7z6FD)

当批题摘描述同时学习 encoder 与 IVF 式分层 ANN，并用可训练路径向量表示树中的位置。候选路径遗漏、索引构建与刷新不因联合训练消失。[Ch76](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)的表示与索引联合验收是比较基线；精确附件缺失，题摘指标不作当批同预算结果使用。

### [ChatKBQA 当批论坛](https://openreview.net/forum?id=tqhAA26vXE)

题摘提出先用微调模型写逻辑式，再检索替换式中的实体和关系；把语义结构错误与绑定错误分开，但后者不能修复所有逻辑式错误。[Ch76](../../../../books/part-07-agent/76-rag.md#关系导航要分开实体身份边语义与查询约束)已有实体、边与查询约束分验；待原附件核 WebQSP/CWQ 的数据、绑定和最终答案对照，不使用 11 月匿名稿补表。

### [Search-Adaptor 当批论坛](https://openreview.net/forum?id=t4HiVGGzML)

当批题摘支持在不更新原文本 encoder 时改其输出向量以适配检索。查询端与库端是否共用变换、库向量是否要重算或重新物化、同一预算下是否反退，仍须核当批原文。[Ch76](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)已有两侧模式和索引相容性；不代用 10-17 已核但后到的 arXiv 表。

### [CLIP/DINO（COMM）当批论坛](https://openreview.net/forum?id=syoLhUJmth)

**确版和机制。** [04-18 历史论坛](https://web.archive.org/web/20240418080400id_/https://openreview.net/forum?id=syoLhUJmth)仍指当批 `91a959e4…`；实取 [04-10 匿名 PDF](https://web.archive.org/web/20240410181444id_/https://openreview.net/pdf?id=syoLhUJmth)，不用 10-16 的 arXiv 版补表。§3/Fig.3 比较同一视觉主干的读层及层间融合方式；在 DINOv2 中，19–24 层的简单均值优于全层简单均值。§4/Fig.4 的 COMM 分别融合 CLIP、DINOv2 的多层特征，将 DINOv2 经 MLP 对齐后与 CLIP 特征拼接、投影，再和文本 token 一起送入语言解码器。这里改变的是输入给解码器的视觉表示，不是只修改语言端提示。

**对照和反侧。** 匿名稿 Table 1 使用比 Shikra 原设置更少训练迭代的 CLIP 第 23 层基线。CLIP 多层融合的平均指代表达理解准确率从 47.3 升到 70.0，Flickr30k 的 CIDEr 却从 80.7 降到 79.3。COMM 的平均指代表达理解为 72.8，低于 DINOv2 多层融合的 73.1；COMM 的 Flickr30k 为 81.9。无 MLP 的 DINOv2 基线不能把多层设置的差额只归给读层；双主干也未做端到端预算验收。未复现，不从该表推断最优层、绝对能力或服务加速。

**Books：已有覆盖。** `MULTIMODAL-REPRESENTATION` [Ch23 的 producer/consumer 配对](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#producer-层与-consumer-层必须配对选择)已要求同时绑定视觉读层、连接器与实际消费者，并分验任务质量和执行成本。该稿是较早的受限对照：定位与描述可反向变化，不能从末层或双主干身份中直接选择。保留日报证据，不改 Ch23。

## 5. 缺口与下一步

- **本窗终态保留项：投稿确版。** 19 个入表受阻家族及表外具名条件仅保留历史公开和题摘级贡献线索，不用于正面证据、Books 或无遗漏保证。定点重开按[各条固定附件](../_sources/daily-20231015/ICLR_2024.md#受限材料和定点续做)及[相邻日反查的精确版本](../_sources/daily-20231015/ICLR_2024.md#相邻日报精确题名反查)，接受对应固定 PDF、历史回放可核同指针与内容，或首方可验证等同的 10 月确版。LoftQ 修订 API 需验证，指定 2023 年 CDX 无捕获；[GPT4RoI 和 Online Speculative Decoding](../_sources/daily-20231015/ICLR_2024.md#早稿组的实质修订复查)分别缺当批原表和数字口径。已知较早事件不移动，不以当前可读终稿补原表。
- **本窗终态保留项：机构历史档与暂停入口。** 各机构已到[列明的入口停止点](../_sources/daily-20231015/INSTITUTIONS.md)，§2 受阻的只在对应当日首方技术原件或日期化列表到达时定点重开，不用于正面证据、Books 或无遗漏保证；混元只有用户明确恢复时才重开。

## 6. 复核

复核者：主会话独立复核（非日报及 Ch42 实稿作者 Nietzsche）

结论：通过

独立核 26 个入表家族的公开身份、七项正面证据与 Books 决定，以及其余 19 项的版本差异、隔离和定点恢复条件。按原 API 导出复核 25 个论坛 ID 均为 `everyone`、同一个北京 10-14 公开批次及具体附件；81 条主题题名无重复、34 条另在正式索引，10 条相邻日报触发另记，不把搜索计数作议程全量。核 MiniGPT 的作者仓公开事件与 Table 5、Qwen 固定补丁及实际书稿前后、ChunkAttention 的两阶段合并与成组 kernel 对照、Game LLM 模拟搬运、Dynamics 的同指针匿名稿、S4++ 两项实验排序及 COMM 的匿名原表和 Ch23 层配对。COMM 的 [arXiv v2](https://arxiv.org/abs/2310.08825v2) 为后窗撤回版本，不采用；此处证据为独立存在的匿名会场正文，不以 arXiv 撤回版或后版替换。

分层复查早发排除（LightSeq、DistillSpec、Online Speculative Decoding）、版本错位（LooGLE 的样本数量、GPT4RoI 的待绑定原表）和同日第三方 Speechless 标签与早制品的区别。机构复核采用当窗目录、相邻已读回放和具名事件边界；未宣称逐篇审查全部会场或覆盖不可枚举的机构档案。Ch42 为唯一落书改变，独立读到实际坐标反例和两侧，判通过；静态证据不保证模型早停或服务性能。
