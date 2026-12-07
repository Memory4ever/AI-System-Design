# 2025-08-09 Daily：当日启动与来源停点

- 窗口：2025-08-08 BJT。启动检查：2026-11-22T22:53:42+08:00。重读了 AGENTS、CODEX_RESEARCH_PROMPT、Research/Sources/Report 三合同及 ROADMAP；启动时本日两目录均不存在。仅写本日报及本来源目录；不写 Books、月索引或 State；不扫描周频、不开 Live、不用 Catchup。混元全渠道明确停止，未走官网、搜索、存档、仓库或其他替代入口。
- 已恢复原公告，首批十项收到[实际独立准入回执](CALIBRATION.md#独立准入回执)，6 项通过、4 项关闭；另有 3 项[机构独立准入](CALIBRATION.md#机构独立准入回执)。9 项作者标准证据见 [EVIDENCE](EVIDENCE.md) 与[正式六节报告](../../09/README.md)。不代签独立证据、Books 或整日。

## arXiv 原公告与主题发现

用 [Wayback Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250808130000) 限当日查询，再实际 GET [官方 CS 公告快照](https://web.archive.org/web/20250808130441id_/https://arxiv.org/list/cs/new)；页头为 Friday, 8 August 2025，New 464、Cross 53、Replacement 323，页面分别显示列全。它们是原目录条目，不是研究池。根据[当年公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)归 08-08 BJT。首批 10 个 ID 逐个确认 New；题摘/版本实读边界见校准包。只观察替换栏目数量，暂无具名信号触发，没有逐条打开替换版。

已在同页 New/Cross 对照主题与主分类：训练/量化/后训练（LLM、LoRA、PTQ、policy optimization）、推理与系统（GPU、KV、延时、并行、吞吐、decode）、Agent 与评价（reasoning、tool/agent、benchmark）、多模态/具身（VLM/VLA、world model、diffusion）。标题匹配仅作导流，首批选择还看具体项目问题，普通领域研究及非操作边界以外不展开。复开 [stat.ML 同日快照](https://web.archive.org/web/20250808153638id_/https://arxiv.org/list/stat.ML/new)，实见页头 8 月 8 日和 New 5/Cross 9/Replacement 13；本轮只做已命名项目主题过滤，未据此排尽同义主题。eess.AS 可见最近快照偏后，不用它代替目标日。按同义词和相关标题有界补查未完成；下次先覆盖系统与多模态/具身可能漏过命名的具体线索，不把任何分类或标题命中变成审阅队列。

## 机构定点：GPT-5 与 Qwen

| 具名材料 | 实查口径、去重与停止 |
| --- | --- |
| [OpenAI 官方直播](https://www.youtube.com/watch?v=0Uu_VJeVVfo) | 实读视频原始公开元数据：`startTimestamp=2025-08-07T16:50:42+00:00`（08-08 00:50:42 BJT），`publishDate=2025-08-07T11:36:07-07:00`（08-08 02:36:07 BJT）。两字段分别是流开始与视频发布字段，不给其它制品定日。邻日仅对照[既有日期线索](../daily-20250808/SOURCE.md#gpt-5展示日制品正式发布分开)，以及 [08-10 已归属的 AMA 路由故障](../../10/README.md#4-证据与知识整合)；后者是独立的披露事件，不移动。 |
| [GPT-5 产品正文](https://openai.com/index/introducing-gpt-5/)、[API 开发者文](https://openai.com/index/introducing-gpt-5-for-developers/)、[System Card 官方入口](https://openai.com/index/gpt-5-system-card/) | 分别实开原站入口，均显示 August 7。邻日具名历史原件分别给正文/开发者页面无 offset 的时间字段、卡日粒度或午夜字段以及不同的存档上界；不借直播作任一制品的首公开下界，不把 API 版本名当上线时间。官方旧卡 PDF 链现指向 8 月 13 日更新提示，非等同首版正文；没有读后版替首版，也没有读取操作性风险材料。后续只定点取能绑定各制品/供给表面的独立日期证据。 |
| [Microsoft Azure AI Foundry 公告](https://azure.microsoft.com/en-us/blog/gpt-5-in-azure-ai-foundry-the-future-of-ai-apps-and-agents-starts-here/) | 页面 `article:published_time` 与结构化 `datePublished` 均为 `2025-08-07T17:00:00+00:00`（08-08 01:00 BJT）；正文明确 Foundry 的 GPT-5 可从 API 使用。只确认 Azure 渠道公告与可用性声明，不把这个时间外推为具体区域全面可用、OpenAI API 首次上线、产品正文或系统卡日期；独立回执同意不增新机制。 |
| [Qwen3-2507 官方 News](https://github.com/QwenLM/Qwen3#news) | 08-08 1M 扩展明确列四个 235B/30B MoE 卡，不能回投 08-06 两个 4B artifact，也不记为新权重发布。四个官方当日卡的 Git 提交均为 `Add 1M support`：[235B Instruct](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/8994a5c61363f44ffb93007532ba708bf08a0f73/README.md) 15:19:18、[235B Thinking](https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507/blob/ddee1c5fb2c5406e8315f8a6d47214c74349e15b/README.md) 15:20:06、[30B Instruct](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/3ffd1f50b179e643d839c86df9ffbbefcb0d5018/README.md) 15:20:23、[30B Thinking](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/blob/328ebc6f5c010c68fc02f41a93928b470db77d32/README.md) 15:19:53（均为提交时间、BJT，不冒充首次公开时分）。四卡原生均写 262,144，1M 是显式 DCA 路径。兼容性已独立准入；作者实取四卡，独立端只实取三卡。固定 235B Thinking raw 与评估条件见 EVIDENCE，不宣称矩阵全版运行或有效容量实测。 |

- OpenAI 到期入口补查：[历史 Research index 原件](https://web.archive.org/web/20250808212256id_/https://openai.com/research/index/)实际读到 Aug 7 GPT-5 卡入口及 Aug 5 近邻，不用索引日期替任一制品定日。[API changelog](https://developers.openai.com/api/docs/changelog) Aug 7 条明列 API 三款上线、两个端点及 `minimal` reasoning effort 与自定义工具接口，是不同于 ChatGPT 路由的 API 技术增量，但无明确时区；[Cookbook #2013](https://github.com/openai/openai-cookbook/pull/2013) 08-07 16:57:35Z 合并（08-08 00:57:35 BJT），只给配套指南定日。当前不把发布会作为新机制，不按指南或 Azure 给 OpenAI API 签精确首公开日期。官方 safe-completions 说明页仅登记日粒度、与 GPT-5 的防御目标关联；其后 arXiv [2508.09224](https://arxiv.org/abs/2508.09224)有窗后提交，不用后件替本窗原卡，不读操作性示例。
- Azure 08-08 01:00 BJT 公告确立的是渠道供给及 Standard/Global/Data Zone 可选项，不是 ChatGPT 路由。微软[五月 Build 原件](https://azure.microsoft.com/en-us/blog/azure-ai-foundry-your-ai-app-and-agent-factory/#2-smarter-model-system)已经公布 Foundry Model Router；当日加入 GPT-5 家族/渠道选择，不见新路由协议或机制对照，暂作同发布家族上下文，不单列新机制。08-10 AMA 已归属，不移动。
- 补回[旧卡 URL 的目标窗原始 PDF 快照](https://web.archive.org/web/20250808081747id_/https://cdn.openai.com/pdf/8124a3ce-ab78-4f06-96eb-49ea29ffb52f/gpt5-system-card-aug7.pdf)：实际 HTTP 200 `application/pdf`、59 页，不是今天该 URL 的 08-13 更新提示。原对象 `Last-Modified=2025-08-07T22:11:06Z`，PDF Creation/Mod 元数据同为 `2025-08-07T21:35:38Z`，Wayback `Memento-Datetime=2025-08-08T08:17:47Z`，都落在 08-08 BJT。存档证明当窗原件可见，生成/修改字段不替首次公开钟点，也不给网页和 API 定日。只取 HTTP/PDF 元数据，不读正文风险机制；不新增独立技术候选。

## 日频机构实际边界

| 来源 | 已实查与停止 |
| --- | --- |
| SRC-ANTHROPIC | 官方 Research 现页未展开历史分页；定点确认 [Opus 4.1](https://www.anthropic.com/news/claude-opus-4-1) 为 08-05，竞争评价原站标题日期为 08-09（既有 08-10 日报，未重审其操作内容）。两条邻近锚不证明目录完整；仍需可读目标窗目录。 |
| SRC-GOOGLE-AI | [Google Research 8 月目录](https://research.google/blog/2025/08/)的日期从 08-07 跳到 08-12，08-07 高保真标签一文已在 [08-08 日报](../../08/README.md)收入，不移动。[DeepMind Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)原页 `datePublished=2025-08-05T00:00:00+00:00`；当前 DeepMind News/Publications 未恢复完整目标日期切片，不合并计作完整 Google 覆盖。 |
| SRC-META-AI | [08-11 官方 Blog 邻近快照](https://web.archive.org/web/20250811055509id_/https://ai.meta.com/blog/)恢复了具名入口；其中 08-07 原站的 Biofy 是领域应用，标题、日期与归类足以停止，不读取生物机制。现只证代表样本，未补齐 FAIR 研究原目录。 |
| SRC-DEEPSEEK / SRC-MOONSHOT | [DeepSeek 官方发布目录](https://api-docs.deepseek.com/news/news250821)实际由 05-28 R1 跳到 08-21 V3.1；[Kimi 平台博客](https://platform.kimi.com/blog)站方时间标 08-01→08-22，且目标窗 [Kimi-K2 仓库提交检索](https://api.github.com/repos/MoonshotAI/Kimi-K2/commits?since=2025-08-07T16%3A00%3A00Z&until=2025-08-08T16%3A00%3A00Z)的扩大邻近窗未出现提交。这些已查渠道没有可见本窗事件，不等于全部官方渠道。 |
| SRC-ZAI | 官方 Research 未找到目标窗快照；[GLM-4.5 官方仓库](https://github.com/zai-org/GLM-4.5)近邻仅见 08-09 BJT 的 `update tr`，公开开发者发布页不保留该段。历史论文目录仍缺，不由代码近邻代替。 |
| SRC-BYTEDANCE-SEED | 复取原站 2025 年独立的[论文流](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=true&count=20&page_token=0)及[博客流](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=true&count=20&page_token=0)，用站方 `ArticleMeta.PublishDate` 的 epoch 转 BJT，分别 08-04 Seed Diffusion（305）→08-13 多模态长记忆 Agent（859），08-01 RoboCup（303）→08-14 VeOmni（2003）。两流第 1 页实际跨过窗并延至 6 月，锚点间无 08-08 条目；只对这两原站流作无命中，不把 CLI/仓库未核分支写成已齐。 |
| SRC-BAIDU-ERNIE | [08-12 中文技术博客原件](https://web.archive.org/web/20250812044456id_/https://ernie.baidu.com/blog/zh/)实际仅见 ERNIE 4.5 开源页及独立论文栏目；GitHub 不等同博客。[#1098](https://github.com/PaddlePaddle/ERNIE/pull/1098) 08-08 01:36:11Z 合入 develop，改变 MoE checkpoint 转换输入约束及索引映射，已过具名准入。[#1090](https://github.com/PaddlePaddle/ERNIE/pull/1090) 是 XPU 测试/配置变更，不能推出通用加速或硬件完成；[#1101](https://github.com/PaddlePaddle/ERNIE/pull/1101) 加 MetaX 特定快速指南，未给独立机制；[#1106](https://github.com/PaddlePaddle/ERNIE/pull/1106) 是 VL 分支配置默认和序列化行为，先不写成新内核或已发版；[#1110](https://github.com/PaddlePaddle/ERNIE/pull/1110) 改数据路径字段解析与校验，作维护而非新训练方法。 |
| SRC-XIAOMI-MIMO | [MiMo-VL 官方更新原件](https://github.com/XiaomiMiMo/MiMo-VL/commit/c7963363006766f941115a457d9bdee807918e0d) 08-08 12:12:21Z 提交，对当日公告有明确时点；两张官方 [SFT](https://huggingface.co/XiaomiMiMo/MiMo-VL-7B-SFT-2508/blob/78ec6fab8af079cb2e962a550665cb95f0d876c0/README.md) / [RL](https://huggingface.co/XiaomiMiMo/MiMo-VL-7B-RL-2508/blob/519302b4b9c456e9ca6295de22d1077699d814c6/README.md) 卡同日在更新。两仓历史有 08-07 UTC 的早期上传，未证上传即开放访问；不以创建日给权重首公开定日。仅当日公告事件和文本模式控制约定通过准入。 |
| SRC-MINIMAX | [原站 Speech 2.5 公告](https://www.minimax.io/news/minimax-speech-25)标 2025.8.7 日粒度，未绑定更精确时区；可见的发布材料仅按范围查非操作性模型/服务差额，不读取或记录语音模仿示例。M1 目标邻近窗无提交，本轮 Blog 只恢复后段单元，英文/中文技术与 Agent 子流仍缺具体日期边界。 |
| SRC-TENCENT-HUNYUAN | 用户明确全渠道停止；未访问，不以查询、转载、归档、代码仓库或其他方法补。 |

## 日级停点

- 2026-11-23 作者续跑：以[实际报告](../../09/README.md)和[独立首六读证](REVIEW_20261123.md)为准。9 项原有归属不改，新增 12 项精确 v1 作者标准审阅，共 21 个家族；后 12 项未独立验收。前三处采用条件已独读，写入及 Hume 实际 POST 按回执后到，不提前标整合。
- 本轮具名机构入口实际查回 [Anthropic News 与 MiniMax 中文新闻](#本次续跑的机构实取)，并确认 ERNIE 中英论文与 Meta/Z.ai 历史边界。未恢复的历史子流只在取得有目标窗日期与实际条目的可读官方列表或具名首发原件时重开；不让缺片支持无遗漏，不从创建/更新时间推测发布。
- 下一步先送后 12 项与[强信号/分层样本](#强信号处置与普通分层样本)独核；据指出的共同错误定点扩查，不重扫 New/Cross/Replacement。混元全渠道不查、不替代，无 Catchup，不移动 08-10 AMA；无整日验收。

## arXiv 具名主题补检

将原 CS 公告的 New/Cross 按系统（调度/迁移/打包、异构网络仿真、编译/硬件代码）、多模态（压缩回放、视觉语言动作表征）与训练（跨语言可验证奖励）复取；同时核 `speculative decoding`、KV/prefix cache、policy lag、MoE、RAG 的相关同义信号。仅对下列六个相交条目打开 v1 完整题摘；均在 New，表中数字是公告位置。没有纳入其余匹配标题，也没把已排 04917 重审。尚未完成以原类公告/同义词查漏 IR/MA、系统和多模态其余具体边界；本次有界结果不可写成完整覆盖。

| 公告位次 / 精确 v1 | 本轮只到题摘的处置 |
| --- | --- |
| 53 · [04865 Agnostics](https://arxiv.org/abs/2508.04865v1) | 后续候选：把测例转为共享 I/O 可验证契约，RLVR 执行跨语言复用。检查训练数据转换的语义损失、编译/执行隔离与等数据基线；不跟执行包或任意代码控制。 |
| 95 · [04953 Tesserae](https://arxiv.org/abs/2508.04953v1) | 后续候选：把训练作业迁移/packing 约束转成图匹配；核排队负载、迁移预算和 JCT/makespan 对照，不从最高倍数泛化。 |
| 116 · [05001 CRAM](https://arxiv.org/abs/2508.05001v1) | 边界：变换编码器时用旧版本解码并用新版本刷新滚动缓冲，是可迁移表示生命周期线索；只给视频持续学习分类对照，需判断能否形成直接项目命题，不把规模当否决理由。 |
| 266 · [05266 RTL Code](https://arxiv.org/abs/2508.05266v1) | 排除对照：有人工错误归类和 VerilogEval，不能称无评价；当前差额主要是领域 RAG、规则检查、格式桥接、仿真纠错的组合，题摘未提供改变通用生成/验证接口的证据。 |
| 303 · [05342 GF-VLA](https://arxiv.org/abs/2508.05342v1) | 边界：演示编码为时序场景图再交给分层策略，范围上是真实 VLA 设计；四组结构化组装尚不能建立一般泛化。后续只核非操作表征、评价及与未融合基线的差额。 |
| 320 · [05370 Heterogeneous LLM Simulator](https://arxiv.org/abs/2508.05370v1) | 后续候选：设备组/并行轴对应及非均匀工作量划分使模拟器能表达异构部署，不把早期模拟输出写成真实训练验证；需有硬件/网络校准或明确仅仿真结论。 |

这六个是第二轮题摘处置，不是新增独立通过项。与同类阈值有关的深入证据须经校准，不与首批六条的实际审阅混写。

## 本次续跑的机构实取

- [Anthropic Research 08-08 存档](https://web.archive.org/web/20250808204939id_/https://www.anthropic.com/research)实际 GET 成功。显示 Research 封面，hydration 中识别到 Persona Vectors 的 `publishedOn=2025-08-01T12:38:00Z`；08-07 的 `siteSettings._updatedAt` 是页面状态而非条目。该快照未给可枚举的目标窗研究目录；停止在这个确切缺片，不称全缺或无命中。
- [DeepMind 新闻近窗页](https://web.archive.org/web/20250808181232id_/https://deepmind.google/discover/blog/)读取首段 Aug 7 Perch 领域材料与 Aug 5 Genie 3。前者仅标题/领域归类，不读生物机制。[Publications 近窗原页](https://web.archive.org/web/20250808222203id_/https://deepmind.google/research/publications/)可读日期；第 1 页最新 Aug 1 Visual Intention Grounding，其后 07-16、07-01 等更早条目。和 Google Research 08-07→08-12 月档分计；只对当时官方首段及相邻边界下判断，不保证目录外发现完整。
- [Meta FAIR 08-13 Research](https://web.archive.org/web/20250813193648id_/https://ai.meta.com/research/)原页显示 V-JEPA 2、SAM2、Movie Gen 等长期项目卡，无目标窗发表流；不把动态项目页当历史日期切片，也不以 Biofy 领域样本替代 FAIR。
- [DeepSeek 官方主页](https://www.deepseek.com/)项目入口和官方 API news 同样给 R1-0528、V3.1 两侧具名锚。只停止这个发布面，不由它证明没有原站目录外论文。
- Seed 在两条原站日期流外增加 [官方 GitHub 具名组织线索](https://api.github.com/search/repositories?q=org%3AByteDance-Seed+created%3A2025-07-26..2025-08-16)。5 个建仓日期命中不是发布数；用 default history 复查目标近邻没有具名 commit。续核 `seed-oss` 当前历史最早 08-20 UTC、`cudaLLM` 08-06、`WideSearch` 08-11、`m3-agent` 08-13；`manip-as-in-sim-suite` 当前 default 历史未返回 09-01 前提交，08-08 建仓不证公开，只有可确定的 release/论文差额才重开，不读控制实现。上述是当前保留的历史，不证明其它分支从未公开。
- [MiniMax 英文新闻](https://www.minimax.io/news)、[中文新闻](https://www.minimaxi.com/news)和 [Agent Tech](https://agent.minimax.io/docs/techblog)当前入口可读后段，不含可核本窗日期列表；Wayback Availability 最近命中均落 2026 年，不能拿作 2025 年原始历史切片。Speech 2.5 仍只定到原站日期精度，不读操作细节。
- 补取 [Anthropic News 近窗原件](https://web.archive.org/web/20250808163536id_/https://www.anthropic.com/news)，首个普通公告段为 08-06（含组织任命及安全工具更新）→08-05 Opus 4.1；不读安全工具操作。当前官方 sitemap 的 220 个 research URL 都用 lastmod，未见 2025-08-0* 切片且不能当首发布日期；独立 Research 索引仍缺，不把 News 等同 Research。
- [Meta FAIR Publications](https://ai.meta.com/research/publications/)近窗档查询最近返回 2026-10，不采作目标日；Blog 原档所见 Seamless Interaction 对应[官方论文条目](https://ai.meta.com/research/publications/seamless-interaction-dyadic-audiovisual-motion-modeling-and-large-scale-dataset/)及 [arXiv:2506.22554](https://arxiv.org/abs/2506.22554)的 2025-06 已有论文，不把该 Blog 索引当本窗发布。另有 Meta 作者的 04711 当天 arXiv New 实际采用，按一家计算，不声称 FAIR 发布目录齐全。
- [GLM-V 官方版本说明](https://raw.githubusercontent.com/zai-org/GLM-V/main/README.md)给 GLM-4.5V 08-11，未归入本日；Z.ai Blog 历史索引可定位档离目标窗过远，原 Research 切片仍缺。
- ERNIE [英文 Publication 历史快照](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/publication/)可读，仅见 ERNIE 4.5 Technical Report；中文 Publication 当前页不保留历史列表，最近存档偏到 11 月，未用来推断 08-08 零命中。
- [MiniMax 中文新闻 08-09 近窗原档](https://web.archive.org/web/20250809102736id_/https://www.minimaxi.com/news)实见 M1、Speech 2.5、Speech 02、Hailuo 02 的公开入口。中英 Speech 2.5 原公告均展示 08-07，页面内部日期序列化 `2025-08-07T00:00:00.000Z` 不是首上线时刻；既有 08-08 日报已排除同一新闻，不移动。不把该新闻快照当中文/英文技术博客或 Agent Tech 历史目录。

## 本次续跑的主题实取

在原 CS New/Cross 上用 RAG/rerank、role-aware routing、shared memory、训练/调度、量化/稀疏等主题取交集，实读新增具名 v1，不形成全目录队列。cs.IR/cs.MA/cs.DC/cs.RO 的 /new 最近存档分别偏到 08-09、08-05、08-07、08-06 UTC，不用错日栏目代目标日；以总 CS 原件新列及 Subjects 路由补查，以下不是全量独核。

| 精确原件 | 探到的证据与停点 |
| --- | --- |
| [04865 Agnostics v1](https://arxiv.org/html/2508.04865v1) | §§3.1–3.3、4.3、App A/B 的局部证据：共享标准 I/O 可验证接口，对不能可靠转写的测试不是等价变换。五种语言是分别适配 variant，MultiPL-E 未覆盖 OCaml/Fortran，拒绝采样成本是估计而非等预算对照。不进一步核可执行配置；当前仅作者预筛/抽核。 |
| [04953 Tesserae v1](https://arxiv.org/html/2508.04953v1) | §§3–4、6.1–6.3：固定调度优先级后用层级指派减少跨轮迁移，在同 GPU 数与离线共置 profile 下配对 packing。32×A100/8 节点相对 Tiresias 的 1.62× 平均 JCT、1.15× makespan 与大规模模拟分开；迁移数目标不是任意拓扑最小停顿。停在作者预筛/实机边界。 |
| [05370 Heterogeneous LLM Simulator v1](https://arxiv.org/html/2508.05370v1) | §§4–5：设备组、并行轴映射、非均匀分配与链路延迟分开。GPT-6.7B/13B/Mixtral 的一次迭代分项；系统层未完全实现，异构 FCT 图只改变互连仿真，不是完整异构训练预测的校准。作者预筛/必要反侧，后续只挖未证明机制。 |
| [04903 RCR-Router v1](https://arxiv.org/html/2508.04903v1) | CS New #73，角色/任务阶段选择 share-memory 片段，按每 agent token cap；表 2 在 2048 上限比较三组多跳 QA 对照，附录分别定义实际 wall time 与并行估算，不能直接变成负载 SLO。当前有 2025/2026 后版，无明示撤回，不拿后版回填。 |
| [05512 RankArena v1](https://arxiv.org/html/2508.05512v1) | CS New #398，§§2–3 是同 query 盲配对、listwise 标签和模型/人评的结构化记录；图 6 聚合偏好相关且有偏离，非逐例一致证书。CIKM 后续接受不改 v1 公告日。作者仅预筛/有限裁判口径复取。 |
| [05257 MoBE v1](https://arxiv.org/html/2508.05257v1) | CS New #262，§§3.2、4.1–4.3 的共同 basis 与 expert 非共享低秩因子；表 3 参数占比与激活专家数分开，模型总体参数减少不是实测显存/吞吐，作者没有报告完整在线推理带宽对照。当前仅作者预筛/必要反侧。 |

另定点实读 New #2 [04711](https://arxiv.org/abs/2508.04711v1)、#117 [05002](https://arxiv.org/abs/2508.05002v1)、#254 [05239](https://arxiv.org/abs/2508.05239v1)完整 v1 题摘。04711 是推荐上的 jagged tensor CP，提交记录 07-23 与 New 公告要区分，不能因推荐领域否决并行机制；05002 只在语义计划/下游可互换接口能形成增量时升候选；05239 的 functional-network 比喻不足，仍需具名保持的支路/公平剪枝对照。三条留作入口，不已审也不套用首批批准。

上述预筛停点已推进：04865、04903、04953、05370、05257、05512、04711、05002、05239、05001、05342、05557 均核了精确 v1 的必要段落并进入[正式候选及证据](../../09/README.md#3-候选与判断)。原有 scope 不追 v2/v3 全文；HSTU 的后来 ACM [RecSys 论文项目](https://recsys.acm.org/recsys25/accepted-contributions/)与早提交字段皆不能替代本窗原 New 公告。05002 仅取 v1，2026 后版不回填；05557 只取防护评测，表 2 与正文的反侧记在正文，不引数据样例。

## 强信号处置与普通分层样本

同一 [08-08 CS 官方原公告](https://web.archive.org/web/20250808130441id_/https://arxiv.org/list/cs/new)只筛通常可读的 Comments 中 `withdraw`、`erratum/corrigendum`、`corrected`、`major revision` 等具名信号，排除停查来源和操作性风险主题；不是遍历 Replacement 的正文或对任意措辞保证召回。该枚举在 Replacement 有 11 条：下表对 6 条接近主线或看似接近者直接核到精确事件，另 5 条仅在原公告分类（2201.03375 组合理论、2204.12384 量子/经典编程语言、2208.13390 多准则贝叶斯决策、2503.05790 同伦类型、2503.10440 疾病分级），不越界读方法。

| 独立可重开的信号 | 作者实际处置 |
| --- | --- |
| [2412.16936v3](https://arxiv.org/abs/2412.16936v3) #595；[2412.18351v2](https://arxiv.org/abs/2412.18351v2) #597 | Replacement 原件和当前官方 history 明示已撤回。是两个相关 VQA 家族，不因作者相同合并。该版本不评分、不开旧版或形成 Books 证据；按标题和 ID 定点查当月报告与 Books 未见活跃采用链。 |
| [2508.01151v2](https://arxiv.org/abs/2508.01151v2) #760 | 官方 08-08 Replacement 的 Comments 明说只纠正题摘笔误、PDF 未改；排除新的纠错事件，不阅读生成安全示例、机制或复现。2026 v3 不回填本窗。 |
| [2507.22769v2](https://arxiv.org/abs/2507.22769v2) #752 | 原公告和正式版本页均只订正两条参考文献的作者并删除一条重复引用；不是模型验证机制变更，也不把驾驶领域应用的题名当安全改善。 |
| [2503.24105v2](https://arxiv.org/abs/2503.24105v2) #641 | 作者说明增补 Lemma 13 证明并改笔误；所指是离散时间控制对象的输出同步，不是 LLM Agent 协作。明确存在形式变化，不以元数据名义抹掉；因范围停止，不读证明。 |
| [2310.00539v3](https://arxiv.org/html/2310.00539v3) #814 | v3 原件明确修正定理 2 原证明的技术缺陷，作者声明主结果不变。当前 v4 更新引用不能反推本窗仅修引用。固定置信最优臂辨识未给本项目直接训练、评估或调度消费者，停止于资格与纠错身份，不读全证明。 |

普通分层可复核样本共 **9 条**，这是样本数而非总排除数。前 4 条已有[主会话独立初筛](CALIBRATION.md#独立准入回执)，其余 5 条仅作者定点检查，供非作者再抽；不要把本表写成全量分层已签。

| 分层 | 代表样本及排除理由 |
| --- | --- |
| 领域检索/应用 | 04710 AQgR 有专业人工评价，缺新检索/核验契约；04721 Telecom Voice Agent 的单组件 RTF 不是端到端时序；[05503 AutoIAD](https://arxiv.org/abs/2508.05503v1)在 MVTec AD 有框架/消融，仍是面向单任务的 manager+领域知识库，未得到可迁移的状态/提交或预算边界。 |
| 系统/实现边界 | 04917 的稀疏求解有 GPU 机制，但未给 AI 系统消费者；[05266 RTL Code](https://arxiv.org/abs/2508.05266v1)有人工错误归因和 VerilogEval，贡献仍是领域 RAG/规则/格式/仿真组合，不是无评价。 |
| 综述 | 05547 是未标注视觉语言分类；[05294 Embodied Agentic AI](https://arxiv.org/abs/2508.05294v1)是项目收集及角色分类，两者没有改变部署或评价选择的新增证据，不按综述标签自动拒。 |
| 通用方法与行为观察的范围门 | [04843 Unified Flow Matching](https://arxiv.org/abs/2508.04843v1)有混合型时间点过程的真实机制，但未建立与主线基础模型数据/生成消费者相连的命题；[05344 NomicLaw](https://arxiv.org/abs/2508.05344v1)以投票代理观察信任/互惠，未独立验证该量尺或提供可迁移协调/执行边界。 |
