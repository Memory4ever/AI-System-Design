# 2023-10-20 日报来源账

只服务北京时间 2023-10-19（UTC `[2023-10-18 16:00, 2023-10-19 16:00)`）。本对话负责 10-20 作者；10-18 的主对话复核、10-19 的其他作者均不在写入范围。只维护日文件和当日来源账。

## arXiv 窗口与实取

- [arXiv 官方榜历史回放](https://web.archive.org/web/20231019134727id_/https://arxiv.org/list/cs/new)，解码原件 1,097,291 bytes，SHA-256 `9ccb756aaa49470272778ba3ad9ebc544ddf386eb1448ad4367c61b289776d72`。New #1–304、Cross #305–336、Replacement #337–567，567 个各异 ID，三标题都是 Thu, 19 Oct 23；回放 13:47:27Z（北京 21:47:27）在窗内。[2023 年官方日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)只给名义的 Wed 20:00 EDT / Thu 00:00Z，不把提交字段、列表日期或快照钟当每条首次发布秒。
- 初筛按 cs.CL/LG/AI 语言建模、适配、评估、检索与 Agent；cs.CV/RO 取基础视觉、生成和良性闭环；cs.DC/AR/OS/PF/PL 取低精度、通信、恢复、kernel 与服务；cs.IR/MA 取检索和协作。对总榜逐分区作标题/类别主题搜索与邻近标题查漏，读取具名 v1 的题摘与必要章节，不将 567 当全文工作量，不用 Catchup。主题词包含 token/representation、attention/parallel/memory/width/latency、preference/uncertainty/grounding/retrieval、image generation/caption/composition、checkpoint/benchmark 等，并实读不含词的高信号近邻。物理、专业医疗和通用图算法不因同类目进入。

## 早稿与代表性排除

| 榜单位置 | 原件与定点处置 |
| --- | --- |
| New #14 Self-RAG | [原论坛](https://openreview.net/forum?id=hSyW5go0v8)的公开批次北京 10-14，见[邻日实际 note 核验](../daily-20231016/DISCOVERY.md#具名-iclr-与作者线索)；当前日报保留可绑定当窗的代码差分，不重复纳入论文核心。 |
| #222 Fast Multipole Attention | [早稿论坛](https://openreview.net/forum?id=nkUQPOwYy0)与[10-15 早批收据](../daily-20231015/ICLR_2024.md#相邻日报精确题名反查)已见近细远粗主机制；固定匿名件 `f1a23649840c1634a20e47b89f569d51877204dc` 本轮未恢复可比全文，不重新首发，确有重要版本差才重开。 |
| #49、#174、#183 | 安全范围停止：只作相关主题与边界辨识，不取或展开攻击优化、复现和规避。不是候选，防御研究另依可验证的良性命题判断。 |
| #4、#5、#23 | 通用方法教学、医疗 CV 综述、一般强化学习问题不提供本项目限定主线的新机制，不进一步审阅。 |
| #21、#85、#121、#172、#228、#231 | [GPO](https://openreview.net/forum?id=DpFeMH4l8Q)、[SOTOPIA](https://openreview.net/forum?id=mM7VurbA4r)、[Choice calibration](https://openreview.net/forum?id=pVKEFtGkM6)、[多智能体早稿](https://openreview.net/forum?id=krIOxfqsOh)、[Group Invariant](https://openreview.net/forum?id=fwCoLe3TAX)、[长度外推](https://openreview.net/forum?id=0sbIEkIutN)由官方标题查到同题 ICLR 公开批次（北京 10-14）。SOTOPIA 匿名件预览已显示角色场景与七维评估，同题后版不可当早版。固定附件或 `/notes/edits` 受限；只隔离未知版本差，#172 的撤回状态仅属其 ICLR note。 |
| #15、#64、#97、#189、#287、#289 | 同题官方标题查回 GenEval [NeurIPS note](https://openreview.net/forum?id=Wbr51vK331) 为 11-02 公开；Word-Pooled [EMNLP](https://openreview.net/forum?id=O9zrG7NB3X)、ASPIRE [EMNLP](https://openreview.net/forum?id=haPIkA8aOk)、Unanswerability [EMNLP](https://openreview.net/forum?id=mCnBRLJuhY)、Cartography [EMNLP](https://openreview.net/forum?id=BMIjPXooNq)、SHARCS [EMNLP](https://openreview.net/forum?id=M1GRz46Ahz) 的结果均为 12-01 公开；接受日期/DBLP 记录不替代公开时钟。同名多模态 SHARCS 不是本篇。原榜 New 列与各自 exact-v1 是当窗原件，不用会议后版补表。 |
| #37、#233 | Personalized Soups [同题 AFM](https://openreview.net/forum?id=EMrnoPRvxe) 为 2024 后版；DeepMind [Oct 18 题录](https://deepmind.google/research/publications/45425/)链接 arXiv 家族，另有[同日官方说明](https://deepmind.google/blog/evaluating-social-and-ethical-risks-from-generative-ai/)与当窗 arXiv 榜，先不把题录日当再次发布。 |
| #251 IPO | 现有[早发归属保留](../daily-20231016/DISCOVERY.md#具名-iclr-与作者线索)：作者条目为 10-15 而缺冻结公开时钟／附件。此次原榜和 [arXiv v1](https://arxiv.org/abs/2310.12036v1)只确认当窗 arXiv 事件。仅在能确定旧正文公开时间和与 v1 的重要实质不同后重开，不把 v1 或后来会议版认作当窗首发。 |
| #95 Softmax attention 表达比较、#276 FACTCHD | #95 §§1.1/3 的存在性分离针对特定线性归一族，不能据此裁定所有线性注意力、实际延迟或更换决策；Ch22 已覆盖聚合与寻址混叠。#276 §§3.5–4.2.4 分离二元事实标签和解释的字面重合，后者没有获得独立事实正确资格；Ch66 已有 verdict 与理由分审。两件不改变具体系统或读数默认，未入选。 |
| #305 与部分跨类／低相关项 | #305 已有 10-01 v1，只是跨榜再见；#52 时序存储、#170 边缘机器人应用和 #219 专题综述缺本系统主线贡献。#265、#531、#552、#554 按安全边界止于主题排除，不展开相关技术路径。 |
| #44、#148、#280、#302 | 公开同题 ICLR note 分别为 [Eliciting Human Preferences](https://openreview.net/forum?id=tqiAfRT1Lq)、[Progressive3D](https://openreview.net/forum?id=O072Rc8uUy)、[AdaLink](https://openreview.net/forum?id=q8mZ8AVl5d)、[Long-Form QA](https://openreview.net/forum?id=mCnWT9OVvK)；官方标题搜索均有 `odate=2023-10-13T16:17:52Z`（北京 10-14）。原始信号分别是生成式询问、区域编辑、输入端适配、受控检索对照；#302 另有[既有早批收据](../daily-20231015/ICLR_2024.md)。四个 note 的 PDF 路由和各自固定 PDF URL 本轮分别实试，均 HTTP 403；具体附件见下。#280 的 ICLR note 撤回状态不等于 arXiv v1 撤回。不得以放榜重收；差额只在取得当批原文后再分主题复算。 |
| #59、#74、#113、#229、#291 | 补批原榜 New 身份和 exact-v1 均直接匹配；同题可识别的较晚公开 note 分别为 [EMNLP](https://openreview.net/forum?id=Md1YdfqAed)、[EMNLP](https://openreview.net/forum?id=KCe98ynJl3)、[NeurIPS workshop](https://openreview.net/forum?id=xaqoZZqkPU)、[EMNLP Findings](https://openreview.net/forum?id=8IrFLWRvuW)、[COLM](https://openreview.net/forum?id=NV8yRJRET1)。#229 与同名 ICML 表示学习论文不是同家族；#113 与 2024 年加入学生侧选择的 Selective Reflection-Tuning 分开记。#291 的后到正式版不补阶段表。 |
| #217 MusicAgent | v1 §§3–4 给出音乐工具依赖、现成工具路由及演示，提到 CPU 存放、使用时搬 GPU，但未比较替代策略的端到端延迟、驻留或可靠性；不是新的调度决策证据。只读论文介绍与结果范围，未运行，也不采不必要的执行流程。 |

四个早稿恢复入口：[GATE d99c756](https://openreview.net/pdf/d99c75612eb168461cf2dedbc8a1536d1f186dc1.pdf)、[Progressive3D 2a1b5b2](https://openreview.net/pdf/2a1b5b232b77d3ebf1e1f3372960b6116ef32843.pdf)、[AdaLink bfdda99](https://openreview.net/pdf/bfdda991f702e5ecd791ede2db46ebde45aa87d5.pdf)、[Long-Form QA e0fe0d5](https://openreview.net/pdf/e0fe0d5274b3e84717d81440d2f6e85fe18aa9ca.pdf)。当前 note 所列 ID 本身不证明附件内容是首发时字节；恢复后还需用带公开时钟的同期原件/快照绑定，再与当窗 v1 检查人评试验、编辑消融、同预算适配或固定文档的最小实质差额。后版标题、摘要和接受时间不代证，不把未知差额处理成「无差额」。#189 已核正到 `mCnBRLJuhY`（`odate=2023-12-01T19:42:59Z`），`mCnWT9OVvK` 只归 #302；原 arXiv 候选日期不改。

## Qwen 和 Self-RAG 制品

- Qwen [父 3885918 的实际源码](https://raw.githubusercontent.com/QwenLM/Qwen/3885918ab1c2d5694674bba70c1199b256a9b86b/finetune.py)与[子 07de511](https://raw.githubusercontent.com/QwenLM/Qwen/07de5117668ee333bea70a3b0d3bb84a9a557d05/finetune.py)均实取；[比较差分](https://github.com/QwenLM/Qwen/compare/3885918ab1c2d5694674bba70c1199b256a9b86b...07de5117668ee333bea70a3b0d3bb84a9a557d05.diff)只有 `finetune.py`。将两固定文件交 `python3 -c 'import ast,sys; [(print(f),ast.parse(open(f).read())) for f in sys.argv[1:]]' PARENT CHILD`，父通过、子 305 行 SyntaxError。GH Archive [15Z](https://data.gharchive.org/2023-10-19-15.json.gz) 的 PushEvent 32695910126 含相同 before/head（`refs/heads/main`），公开 15:10:45Z；不要用子 commit 自身日期或 PR 文字替代公共上线。PR 后两笔 README 的 commit 日期已越右界，不是该窗证据。本窗不是 10-17 GPTQ Int8 发布复用。
- Self-RAG [08Z 原事件](https://data.gharchive.org/2023-10-19-8.json.gz) 32682521551，08:00:34Z / 北京 16:00:34，`before=288e418080fe9e10c96407f2d9b44754b9c073a4`，`head=9d9cd1c8e5e5ecf12a2fca26383d4513c0655e8e`。实读 [patch](https://github.com/AkariAsai/self-rag/commit/9d9cd1c8e5e5ecf12a2fca26383d4513c0655e8e.patch) 中 README、`retrieval_lm/run_short_form.py`、`run_long_form_static.py` 的父子 hunk。另有 00:36:29Z 事件 32674912170 的添加 arXiv 链接，不是算法增量；不用晚于此窗的 20:32Z 提交反填 retriever script。日稿仅采用直接差分，不声称完整脚本复现。

## 替换版收口

日报保留 #361、#412、#442、#501、#519 五个有证据或因果边界增量的 arXiv 替换，并逐项锚父版。其余定点结果如下，不把题名重复或页数变化当修订贡献：

- #413 VERITE [v2](https://arxiv.org/pdf/2304.14133v2)→[v3](https://arxiv.org/pdf/2304.14133v3)，单模态对照 81.0/77.3/76.66 和错配 caption 样例已在 v2，流程图调整不新增那组结果。#423 的防污染范围只看防御性数据政策，主要隔离建议已在 v1；不检查不必要机制。
- #525 CoT Expressivity、#530 Tokenizer Choice、#566 EvalCrafter 的精确父子 PDF 文本扣除 arXiv 版头／分页后无实质增加；此结论不承诺图像逐像素相同。#532 官方 v2 是撤回标记，非正证。#544 TRANSOM v2 已有与 v3 同口径的 512 A100、118→85 天（28%）及 checkpoint 对照，不能把结果重收。
- #522 OSD v2 将实现可用写入摘要，Table 1 已见的 0.65/3.06 同值。[官方仓截至窗界的可见历史](https://github.com/LiuXiaoxuanPKU/OSD/commits/main/?until=2023-10-20) 的近邻 commit 在 10-14，不证明同窗首次对外放件；只凭 v2 的将来式改现在式不建立可比 Git 事件或新的性能事实。如出现同窗公开日志及固定实现差分，再只重核该项；不把旧 ICLR 报告的不同钟或数值当差额。

## 机构定点与重开

- OpenAI：可见 Research 快照 20 个策展项，首项 DALL·E 3 系统卡为 10-03；RSS 当窗 DALL·E 3 产品公告只采当日提供的产品事实。公告的技术简介无可比训练或安全实验资格。10-11 的旧产品回放未见训练报告链接；现可读 [10-20 00:04:38Z 公告回放](https://web.archive.org/web/20231020000438id_/https://openai.com/index/dall-e-3-is-now-available-in-chatgpt-plus-and-enterprise/)虽有链接，已越右界。10-20 02:43:06Z 和 07:01:44Z 的 PDF 历史回放只有前缀，原件 ETag 同为 `0x8DBD0C375F6C669`、原长 28,086,899，源 Last-Modified 10-19 16:50:11Z；二前缀与 [10-23 全体](https://web.archive.org/web/20231023153109id_/https://cdn.openai.com/papers/dall-e-3.pdf)及 [10-28 全体](https://web.archive.org/web/20231028122209id_/https://cdn.openai.com/papers/dall-e-3.pdf)相合。两全体 SHA-256 同为 `a73f80e18ab8295286714eb122c39863a9e9b053160228408014a8bddeba8bbe`，PDF 生成元数据为 10-19 16:28:03Z；当前 CDN 内容又不同。已识别报告体不能搬到右界前的日报；不据此否定任何可能更早的不同确版。仅在取得右界前公开链接／事件与可验证不同原体绑定时重开训练证据。
- Anthropic：实取官网 Research 及 10-20、10-23 两次快照，同一 28 条规范化研究叶，近邻 10-17 叶有实际日期。这是窗后近邻，不证明窗内临时材料不存在；同窗完整目录或具名可定日原件才重开。Google：Research 十月页与两件原文可用，现有 DeepMind 论文题录日期字段无时分，不当独立早发；旧 Publications 仅为 10-01 首屏。
- Meta：旧域 [10-18 23:26:52Z](https://web.archive.org/web/20231018232652id_/https://research.facebook.com/)、[10-19 06:00:34Z](https://web.archive.org/web/20231019060034id_/https://research.facebook.com/)、[06:29:11Z](https://web.archive.org/web/20231019062911id_/https://research.facebook.com/) 三个 HTML 都实取，规范化六件精选 publication 与三篇博客叶链接、顺序相同，原件字节不完全相同。`/publications/` 的同窗 CDX 为空，不从首页外推完整目录。具名 MEG 原页面 [10-18 16:02:07Z](https://web.archive.org/web/20231018160207id_/https://ai.meta.com/blog/brain-ai-image-decoding-meg-magnetoencephalography/) 解压读取：叶日期仍只显示 Oct 18，快照只给公开可见上界。其冻结图像表示用于脑信号对齐和重建，被测机制主要是神经测量应用，不提供本项目新的模型架构或系统设计对照；不为此补推精确首发时分，不用后到 arXiv 代同期原件。
- 对 [当窗 CDX 查询](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20231018160000&to=20231019155959&output=json&filter=statuscode%3A200)逐项验查 exact URL：OpenAI Research 命中 11:25:11Z 并取正文；Anthropic Research、Google Pubs、DeepMind Publications、Meta 新域 Research 与旧域 Publications、Qwen 项目主页、DeepSeek 首页、Kimi Blog、Z.ai Research、ERNIE Blog、MiniMax Blog 返回 HTTP 200 空索引。该结果不覆盖别名、未存页面或站外制品；针对明确入口另保日报 §2 的官网/仓库/制品实证及定点重开条件。
- Qwen：对 [Qwen-7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[Qwen-14B-Chat](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main)、[Qwen-VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)、[7B-Chat-Int8](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat-Int8/commits/main)、[14B-Chat-Int8](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat-Int8/commits/main)五个官方历史按同一 UTC 窗解析，返回 36/34/50/18/18、窗内均零；这五件不是组织全目录。字节官方 2023 题录地区头重新取数后 11 件；SALMONN 归次窗。DeepSeek/Moonshot/Z.ai/百度各已对官网及定点仓库补边，MiniMax 官网可见的是后期条目；这些已查部分不外推到同期缺页。只重开明确归本窗的可复验历史目录或具名原件，不使用 Catchup，不访问暂停来源。
- AILab-CVC/SEED：同日 [09Z](https://data.gharchive.org/2023-10-19-9.json.gz) 事件 `32684758413`（09:15:56Z）提供窗内较早仓树线索，[12Z](https://data.gharchive.org/2023-10-19-12.json.gz) 事件 `32689743060` 固定 README 和同树重建根入口；发布结果以后一笔确证为准。官方 [HF 提交列表](https://huggingface.co/api/models/AILab-CVC/SEED/commits/main)给出同日初建、tokenizer、14B 配置提交钟，不给完整权重历史字节或上线保证。项目页 10-20 的发布标记不挪动，日报的 10-19 只归已公开 Git 制品。[早稿窗口证据](../daily-20231003/DISCOVERY.md)独立保留。

## FreeU 的 Ch24 写前提案

读过 [Ch24「频带、噪声时钟与执行网格分别改变什么」](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#频带噪声时钟与执行网格分别改变什么)的开头与紧随的噪声日程，及 [Ch23「连续表示、离散表示与混合表示」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示)的表示接口。建议 Ch24 仅在频带节总起之后、固定噪声日程之前放一段：扩展到同一去噪块内两条特征的分开控制，不新增章节，不把该案放入 Ch23 的跨模态表示合同。拟来源标记 `SF-2023-ARXIV-2309-11497`，此处不是 Books 写入或独立 PRE。

> 还有一种旋钮不动采样器、时间网格或 U-Net 权重，而是在 decoder 拼接前区分 backbone 与 skip。两条路承担的特征不同，同一倍数不等价于两侧分别调节：FreeU v1 缩放部分 backbone 通道并对 skip 输入作频域低频重权；v2 用通道均值图及每样本 min–max 形成空间缩放，只改前一路的部分通道。若该图无动态范围，原式没有定义，工程上需另设恒等或已验证固定系数的回退。v2 §3/Fig. 18 只展示两组 SD、常数、结构相关缩放的定性对照，不能把 v1 人评或全局收益归给这一变化。额外归一、逐元素倍乘、skip FFT/IFFT、峰值显存与成图质量分开复核；同一模型和提示不代表同一吞吐，也不要跨模型照抄系数。

旧 [作者实现 f138 版](https://github.com/ChenyangSi/FreeU/tree/f138a3b329f9fd1691fbce850fd5fad775cdd193)仍用常数，窗内 [6f47bd6 确版](https://github.com/ChenyangSi/FreeU/commit/6f47bd6d7af7eadd66ab337e43d8a6c5477af86d.patch)仅改论文链接，不冒称当天已发布结构图实现。当前报告的实验原件是[确版 v2](https://arxiv.org/pdf/2309.11497v2) PDF p.10 的 Fig. 18。

## 日终补核的具名版差与排除

- #238 [ICLR 2024](https://openreview.net/forum?id=fx8AJDQRVB)的原公开字段为北京 10-14 00:17:52.796；其同题历史摘要已披露采样空间 MoE、频带解码器及 4×/8× 对照。正文所见 Tables 3–6 不等首发；只在取得[早批固定附件](https://openreview.net/pdf/75f8c680061c29efd313dc439741c5a71f698df3.pdf)或能定日到 10-19 的独立消融时重开。暂停来源不因署名扩展查询。
- #476/#430 的父子确版已实读：ResShift v2 没有 v3 的 B.2 Table 5 同 15 步 I2SB 比较；FORD v2 Table 9 与 v3 Table 5 的同名合作三模型行确有 PIQA 87.21→86.02，未证明实验成因，按确版勘差处理。Both 在上一轮复核标出的 Replacement 栏定点查，不扫描同类其它版本。
- #12 CoMPosT 以同期 New 原榜 ID、确版 v1、同题 [早历史题录检索](https://api2.openreview.net/notes/search?term=CoMPosT%3A%20Characterizing%20and%20Evaluating%20Caricature%20in%20LLM%20Simulations&content=title&limit=12)为依据；可识别的公开 note LGX5hFWPK2 为 12 月，不使用另两条无公开日期的聚合记录替代。只取 Fig. 4 的量尺饱和与另行验收，不开展生成或 persona 配置复现。
