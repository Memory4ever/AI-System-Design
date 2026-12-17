# 2023-11-23 Daily｜来源发现与首批准入校准

- 来源窗：北京时间 2023-11-22，UTC [11-21 16:00, 11-22 16:00)。按本日单独重读合同、来源与上下文；开工时无当日报告或停点。
- [CDX 精确原榜索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231122&to=20231122&output=json&filter=statuscode%3A200&collapse=digest) 有多条 200。[05:38:12Z 原榜](https://web.archive.org/web/20231122053812id_/https://arxiv.org/list/cs/new) 实取 1,143,094 字节，SHA-256 `99da06fcae86f5dce632fda5e0afb1f28f72232f0dcf5e51d4a657948f4564ad`，结尾 HTML 闭合。页头写 Mon Nov 20–Tue Nov 21 来稿、Wed Nov 22 公告；[公告时钟](https://info.arxiv.org/help/availability.html) 的 Tue 20:00 EST → Wed 09:00 BJT。实际 #1–320 新稿、#321–364 交叉、#365–593 修订，#593=2311.11995。序号只表示原榜范围。
- 首轮将 language/foundation model、vision-language/multimodal、diffusion/world model、agent、GPU/CUDA/kernel、quantization、low-rank、fine-tuning/distillation、retrieval-augmented/parallelism 分组从标题字段收窄，再按全题摘核贡献。已完成原标题字段的分页至 #593；不能称全部题摘、全部主题补检或日期复核完成。不同事件和版本分别记录，不重计家族。

## 首批拟入｜已读完整题摘

| 榜位和原件 | 约束 → 新增判断 → 校准点 |
| --- | --- |
| #35 [Concept Sliders](https://arxiv.org/abs/2311.12092v1) | 文本提示未必能表达可连续调节的属性；在扩散模型上学窄 LoRA 方向和可调强度 → 核目标编辑、非目标干扰和多方向组合；需要检查既有项目页/工件是否早于本窗口，以及有限概念不能证明通用可解耦。 |
| #100 [On-device LLM Personalization](https://arxiv.org/abs/2311.12275v1) | 本地适配有用户标注与存储约束；用在线代表样本筛选和稀疏人工标注分配适配预算 → 核对硬件实测或模拟、价值归因及样本外结果；不从端侧部署字样推断隐私保证。 |
| #129 [Do Smaller Language Models Answer Contextualised Questions Through Memorisation Or Generalisation?](https://arxiv.org/abs/2311.12337) | 连续 n-gram 去重可能漏掉非连续语义重合；联合比较输入和标签相似、构造低重合切片，再看仅增加数值任务监督后的变化 → 区别可观察的 overlap 与无法证明的“绝无记忆”。官方不带版本路径只有 v1。 |
| #139 [Post-Training Quantization with Low-precision Minifloats and Integers on FPGAs](https://arxiv.org/abs/2311.12359v1) | 固定位宽不决定实际代价；视觉算例中并列数值精度与 FPGA 成本模型，整数可仍占 Pareto 前沿 → 明确程序测量与硬件模型的区别；不用 2024 v3 结果替换精确 v1。 |
| #145 [The Obscure Limitation of Modular Multilingual Language Models](https://arxiv.org/abs/2311.12375) | 语言模块以金标准语言 ID 选取会漏掉真实前置管线；增加语言识别实路由对照 → 分解模块收益与识别误差，核低资源语言与对照人口。不带版本路径只有 v1。 |
| #167 [Looped Transformers](https://arxiv.org/abs/2311.12424v1) | 学迭代算法未必需要每层不同权重；基于块共享加循环训练做 in-context 数据拟合 → 改变参数规模与迭代步数如何分别计账，核公平预算、训练分布及和通用 LM 的边界。 |
| #181 [HierSpeech++](https://arxiv.org/abs/2311.12454v1) | 自回归语音生成的延迟与内容/声学共同耦合；先构造语义表征和 F0，再生成波形与上采样 → 定点检验质量、速度、数据条件及分阶段边界；只审表征/合成分工，不收可用于滥用的模仿流程或样例。由已发现源定点触发 cs.SD，不扩全类。 |
| #319 [ShareGPT4V](https://arxiv.org/abs/2311.12793v1) | 多模态对齐容易把数据量当改善来源；按数量替换 SFT caption，并以教师少量语料扩大量级 → 核替换对照与完整模型涨分分开，必要查项目数据/权重的早发布与 v1 日期。 |

## 代表排除与待定

- #82 [Attribution 分类框架](https://arxiv.org/abs/2311.12233v1) 完整题摘清楚区分“外部可佐证”与“训练数据有贡献”；暂排除，未定位新增验证机制或对照，不能因概念适用便准入。#102 仅图结构聚类的 GPU 利用，非大模型运行时；#135 仅架构综述，待判是否有具体可改变设计的统一对照而非词表堆列。
- #23、#165、#352、#416、#502 只做非操作性的范围/风险排除或防御边界核对；不收攻击、双用途生物或复现机制。#317 [微调能力保留](https://arxiv.org/abs/2311.12786v1) 题摘明确区分行为抑制与底层能力保留；仅拟考虑受控合成任务证明对防御回归的含义，不纳入移除防护的步骤、动作或复现内容，独立校准后再定。
- #126 [ViLaM v1](https://arxiv.org/abs/2311.12327v1) 的范围内增量可能是指称生成/理解的循环，而非临床任务本身；读 §具体数据/消融，排除领域成绩外推。#215 [Oasis v1](https://arxiv.org/abs/2311.12537v1) 题摘有负样本构造、有限内存自适应去重；需定点核是否是新机制而非把既有过滤拼成平台。
- 高信号 Replacement 起点 #456 DoReMi、#461 Task Arithmetic、#481 Lost in the Middle、#512 Attention Sinks、#515 Knowledge Editing、#524 Two-Layer FFN、#557 Data Contamination Quiz、#558 Diffusion PTQ、#574 FastBERT。首选版本史定位本窗子版本，按受影响结论比较必要父版，不能当新稿。#574 还需与相邻首次公开事件定点去重，不跨日扩大装载。
- [Google Research 11 月目录](https://research.google/blog/2023/11/) 定位 Nov 22 的 [云/气候模拟](https://research.google/blog/improving-simulations-of-clouds-and-their-effects-on-climate/) 应用，按阶段排除，非日级 Google 覆盖证明。其余机构做过官方域名/日期/技术发布的线索搜索，尚未读完适用入口；混元暂停。原榜补检、机构与论文待办相互不阻塞。

**首批交接：** 8 项仍待独立首批准入；已形成 §3/§4 作者工作稿，不是终稿。ShareGPT4V、Concept Sliders 的归属和指定修订已定点校准，后续从末尾停点续。

## 两个官方站点补查

- **拟入：Stable Video Diffusion 技术报告，暂 3+2+2=7。** [作者报道](https://stability.ai/news-updates/stable-video-diffusion-open-ai-video-model) 元数据为 BJT 11-21 19:14:01，只承认早一日已有公告；[作者报告页](https://stability.ai/research/stable-video-diffusion-scaling-latent-video-diffusion-models-to-large-datasets) 自己的 HTML meta / JSON-LD 都是 UTC 11-21 18:00，即本窗 02:00。初始 [XT](https://huggingface.co/api/models/stabilityai/stable-video-diffusion-img2vid-xt/commits/main) 18:59Z、[Base](https://huggingface.co/api/models/stabilityai/stable-video-diffusion-img2vid/commits/main) 19:00:53Z；这证明工件履历在本窗，不声称同一秒已开放所有组件。11-25 arXiv 提交是同一报告家族的后续入档，不改变本窗的技术公开判断。
- [作者技术 PDF](https://stability.ai/s/stable_video_diffusion.pdf) §3/Table 1、Fig.4(c)/(e) 作为核心对照，区分相同样本数量比较与预训练/微调阶段对照；较大的 50M 筛选训练集和较小过滤实验不能合并作同 FLOPs 结果。待独立对照 Appendix E 的评价、每组采样与筛选门槛，核对是否在 `TRAIN-DATA` Ch27 已有相关论点，作者不写。
- **代表排除：** [飞书 2023 秋季大会原演讲](https://www.feishu.cn/content/wechat_post_6515) 开头明确写 11-22，区别此前无原件报道的日期；发布事实包括可按场景选既有底座、敏感信息的输入/输出脱敏拦截、员工权限限制企业知识访问，创建平台明称共创测试。未给 ACL 与检索的具体执法点、缓存隔离、权限变更或攻击防御的实验证据，也无统一发布当日可用性保证。仅作为当窗企业产品事实记录；不是 Seed 或被列出的供应商基础模型/防御机制的新发布。

## ShareGPT4V／Concept Sliders 时间定点

- ShareGPT4V：[项目页](https://sharegpt4v.github.io/) 今日新闻把项目、论文/数据标 11-21、权重标 11-22；查[精确早期首页](https://github.com/ShareGPT4V/ShareGPT4V.github.io/blob/dcfdc0c079bb1dd9cd4b49ed554ffc7fd350e65d/index.html)（11-20T14:23:17Z）与[前窗另一快照](https://github.com/ShareGPT4V/ShareGPT4V.github.io/blob/0f5866d6c71d2b686838a154ca447e28b88643c7/index.html)，两处已有 100K/1.2M、两阶段和同量替换的总体展示，均未找到 arXiv/PDF 论文链接。对应 Pages deployment 有日期，但所取 [状态](https://api.github.com/repos/ShareGPT4V/ShareGPT4V.github.io/deployments/1181969485/statuses) 只返回 inactive、空 environment URL，不当作独立已服务的完整正文。观察到[本窗首页](https://github.com/ShareGPT4V/ShareGPT4V.github.io/blob/4e7d6c36748d293707fbe1dce268031b717cd3a8/index.html) BJT 11-22 10:59:15 含 arXiv 链接；原榜 #319 独立确认公告。只保留本窗 v1 同图表 5 与阶段拆分表 4 的细化证据，早页已出现的概览不算 11-22 新机制。
- [数据集履历](https://huggingface.co/api/datasets/Lin-Chen/ShareGPT4V/commits/main) 11-20 已有带三份 JSON 文件的版本；当时可访问状态不由 Git 时间推断。[模型履历](https://huggingface.co/api/models/Lin-Chen/ShareGPT4V-7B/commits/main) 的空初始提交在 11-20，实际 Add model files 为 11-22T06:14:09Z；当窗 7B 工件是不同事件，同家族不另计。若找到当时带全文的早期 PDF、可审查的新结果和公开证据，只复核论文事件。
- Concept Sliders：作者 [10-30 的具体 README](https://github.com/rohitgandikota/sliders/blob/bed01d21fe49804fb33db5925ef97f0f5ab3b59d/README.md) 与 10-26 工件履历正证同一机制早已存在于版本历史；不是该历时点已公开的证据。仓库 [最早可见 Issue #1](https://github.com/rohitgandikota/sliders/issues/1) 为 11-22T09:27:27Z，即 BJT 17:27:27，只佐证本窗确有公开交流。v1 §4–5 的对照由本窗原榜核定；如恢复更早公开且包含同一方法/实验的全文，再定点改判，不从当前项目页回推。

## 补检交接

- 用同一快照重取复算得到同一 SHA。#5 SemPrompt、#150 ReVisE、#305 SelfOcc 的精确 v1 完整题摘和关键表落入 [日报 §4](../../23/README.md#4-证据与知识整合)，分别保留遗忘反侧、裁判指标反侧和时序监督的任务反侧；不以跨域角度、可视化或物理安全声明替证。
- #75 [FFIP](https://arxiv.org/abs/2311.12224v1) 不按本窗正面候选：[IEEE 原件](https://ieeexplore.ieee.org/iel7/12/10400065/10323219.pdf)同 DOI 10.1109/TC.2023.3334140 标 Date of Publication 11-20，先于此 arXiv 榜；[Crossref](https://api.crossref.org/works/10.1109/TC.2023.3334140) 的 11-20T19:12:52Z 是登记创建，不是公开时刻。两者同一 FFIP 重排/固定点阵列与 FPGA 对照；不因 2024 卷期改写公开顺序。只有找到本次入档不同证据才重开。
- #105 [个性化检索](https://arxiv.org/pdf/2311.12287v1) 提供框架/评价原则，§3–4 未找到作者控制变量的检索或系统实验；#114 [Jup2Kub](https://arxiv.org/pdf/2311.12308v1) 的目标是一般 Notebook 科学流程的依赖捕获和分布式转换，未验证模型训练状态、通信、恢复一致性等本项目机制。两项予以有范围的代表排除，仍需独立抽核。
- #431/#462/#466/#533/#583 已补[定点父子差分](./REVISIONS.md)；现共十四条，七项正面修订、七项定点排除，仍非独立终核。此前 #29/#96/#135/#250 和机构待办更新以下两节为准，不重读已查段。

## 机构原件与日窗停止点

实取于 2026-12-11 北京时间约 13:23–13:27；本窗 UTC 为 2023-11-21 16:00 至 11-22 16:00（右端不含）。CDX 的空数组只说明指定 URL／过滤口径未找到快照，不是来源内容为零。机构名不能替代主题检索。

- **OpenAI：** [精确 Research CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch&matchType=exact&from=20231121&to=20231123&output=json&filter=statuscode%3A200) 有三行；[窗前 11-21 00:23:57Z](https://web.archive.org/web/20231121002357id_/https://openai.com/research)、[窗内 11-22 14:54:24Z](https://web.archive.org/web/20231122145424id_/https://openai.com/research)和[窗后 11-23 16:45:26Z](https://web.archive.org/web/20231123164526id_/https://openai.com/research) 统一解码都是 331,354 bytes、SHA-256 `f86c2c1f627dc9576c8cd2228ffe6c3de7b5a28e82fd539d63b527746812fb07`，可见为 DALL·E 3/GPT-4V 卡等旧条目。按原 HTML 入口复核实际客户载荷：[窗前 11-21 00:23:57Z](https://web.archive.org/web/20231121002357id_/https://openai.com/research/_payload.js)、[窗内 11-21 21:01:19Z](https://web.archive.org/web/20231121210119id_/https://openai.com/research/_payload.js)、[窗后 11-22 22:02:21Z](https://web.archive.org/web/20231122220221id_/https://openai.com/research/_payload.js)、[11-23 08:19:55Z](https://web.archive.org/web/20231123081955id_/https://openai.com/research/_payload.js) 四份实取 HTTP 200，解压后各 202,353 bytes、SHA-256 `a480a72a22c9edcedfbb9523f89cd252dff0c0869edecdb2c813ef898db60e18`，不因压缩传输或 CDX 摘要差异认成更新。只静态解析日期字面量，未执行远端 JS；当窗无日期字面量，目录切片已处理，不对目录外原帖报零。[产品说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 的相邻 11-21 与 11-06 中，前者仅把已有语音开放给免费用户，不是新的技术证据。
- **Anthropic：** [Research CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20231119&to=20231123&output=json&filter=statuscode%3A200) 只到 11-23 03:26:42Z；回放解压 82,154 bytes，前列 10-24、10-23、10-17 后继续更早。[Claude 2.1](https://www.anthropic.com/news/claude-2-1) 现原页标 11-21，HTML UTC 元字段为 `2023-11-21T00:00:00.000Z`，不把其午夜当实际发布时间；11-22 转载不是本窗新发布。
- **Google：** 当月原研究目录载荷（链接见日报 §2）解压 20,678,041 bytes，`.publications` 有 15,115 条，按 `.year` 为 2023 取 522；用 language/foundation model、multimodal/vision-language、diffusion/transformer、model serving、distributed training、inference、generative AI、in-context、reinforcement learning 的标题同义类别取 68 条线索。单行字段为 authors、bibtex、filename_html、is_google、pk、tag_pks、title、venue_html、year，不能按日过滤；不能把 68 写成本窗或复核数。实际 [11-22 13:23:31Z DeepMind 博客](https://web.archive.org/web/20231122132331id_/https://deepmind.google/discover/blog/) 解压 66,800 bytes，首推为 [11-16 音乐生成](https://deepmind.google/blog/transforming-the-future-of-music-creation/)，下有 GraphCast 等相邻/旧项与 `?page=2`；能界定首页视野，不替代深层出版索引。Google 11 月博客的当窗气候稿仍按阶段范围排除，不展开。
- **Meta：** [11-22 00:52:40Z Research](https://web.archive.org/web/20231122005240id_/https://ai.meta.com/research/) 242,659 bytes，可见精选 LLaMA、NLLB 等而非按日全刊；[11-26 Blog](https://web.archive.org/web/20231126113541id_/https://ai.meta.com/blog/) 解压 146,161 bytes，页 1 有 11-16/15 项目、图文和明确下一页。11-19～26 的历史 publications 根和博客 `?page=2` 用 exact CDX+200 均空；若得历史分页载荷或单篇原文只重开所涉主题。Emu Video/Edit 原文在 11-16，不重复。
- **Qwen / DeepSeek / ERNIE：** 同一参数 `since=2023-11-21T16:00:00Z&until=2023-11-22T15:59:59Z&per_page=100`。Qwen、Qwen-VL、Qwen-Audio 与 PaddlePaddle/ERNIE 四个仓的默认主支响应 200 且 JSON 为有效空数组；只关闭分支窗口。Qwen-Audio 公告表的 11-15 论文与 11-30 权重不是本窗。DeepSeek-Coder 唯一提交 [3f8ce219](https://github.com/deepseek-ai/DeepSeek-Coder/commit/3f8ce2191f8523299b4ee19b3fe9c3373f88d298) 02:08:25Z，实际差分只加 README 引用并挪联系方式节号，无权重、生成路径或评价变化。该查询不扩大为其他项目或机构研究覆盖；百度技术博客精确 CDX 无行，千帆月表与空主支仍不是技术目录。
- **智谱：** 日窗主支 4 条，分别是两个主题提交及合并。#411 合并 `28a5851a532f6414deebf1f923bdd6bffff06e4b`、第一父 `d6aa4ef2bbc0e4443d752c6f90c25ed7190eaea6` 对得上实际前后 AST；正文只收显式训练长度/加载形状约束。#407 合并 `d6aa4ef` 为 10:47:56Z，核实际差异是 demo 在多轮调用中隔离原回复缓冲与本次参数文本，不是工具协议、权限、安全防护或机制的新版本；不收不执行其安全敏感的处理路径。研究首页 live 可读，历史 exact CDX 无行，仅关闭当窗代码切片。
- **Moonshot、MiniMax：** Kimi 官方 changelog 早于当前的可见年段仍晚于本窗，历史机构根与平台博客 exact CDX 空；只在取得具名同期技术正文或有日历栏目时重开。MiniMax 中英技术入口可读且当前列表均晚于本窗，中文博客历史 exact CDX 空；2024 Speech-01 回顾只证从 2023 年 11 月起已有服务，未给当窗可验证首发日期、模型版本或正文。不是 11-22 新候选。Seed 11/12 与混元暂停分别保持原边界。

## 二轮原榜主题停止点

- 读取已验 CS 回放至 #593 的题名与 subject 字段，而非把 593 个条目当摘要队列。主题切片含语言模型与长上下文、架构和训练、视频／3D 生成与表示、prompt／Agent、memory／调度／并行、GPU／量化／编译以及检索。可在主类和交叉标签同时检索十二类；原榜精确类别标签数为 AI 131、AR 10、CL 57、CV 189、DC 6、IR 14、LG 206、MA 6、OS 0、PF 5、PL 6、RO 36，互有重叠。OS 仅指该原榜没有该标签，仍用 runtime／memory 等主题查跨类，不据此宣布其他目录无论文。
- 已定位并读原件：#26 [FreeKD](https://arxiv.org/html/2311.12079v1) 表 6/7，SAM 报教师一致率、全频不必优于仅高频；#29 [Pyramid Diffusion](https://arxiv.org/pdf/2311.12085v1) 39,803,142 bytes、10 页，表 2/4 和图 4 已区分初级与完整资源费用；#80 [NeuroPrompts](https://arxiv.org/html/2311.12229v1) 表 1 仅支持美学／偏好代理，[精确 8 月文件提交](https://github.com/IntelLabs/multimodal_cognitive_ai/commit/999da9df1b6228fa27fbc220a20d50f8a32bf6a1)只加 README 的 Coming soon，不含论文结果；#96 [KDA](https://arxiv.org/pdf/2311.12268v1) 表 3 狭义语义监督替换和分布损失分开；#216 [ICL minima](https://arxiv.org/pdf/2311.12538v1) 2,721,673 bytes、14 页，正文保留模型起点及 A.2/A.4 反侧。五项均落 §4，尚待独立核。
- #135 [Long-context Transformer Survey](https://arxiv.org/pdf/2311.12351v1) 24,640,278 bytes、35 页；§3–7 分类技术，§8 汇总评价和工具，未定位同协议可推翻原判断的新实证，代表排除。#250 [GPT4Motion](https://arxiv.org/pdf/2311.12631v1) 49,324,381 bytes、12 页；§4.3 明确只对比三例，§4.4 只在单个文本条件做示例消融，固定渲染／扩散组件组合的收益没有独立测试足以采作新的控制边界；保留为具名排除，未否认外部模拟器能生成条件。
- 主题分层代表排除：#18 [FS-CS](https://arxiv.org/html/2311.12065v1) §5 Table 1 只有全管线与异构模型对照；图 9 单个判断／重试例不隔离反馈，也不证 Agent 通用执行可靠。#83 [CNN 加速器层间流水](https://arxiv.org/abs/2311.12235v1) 核完整题摘，收益以特定 CNN 与 SIMBA/Eyeriss 模拟代价为边界，未显示基础模型组件或通用运行时机制。#163 [Visual Analytics](https://arxiv.org/pdf/2311.12418v1) 用三个个案展示可视工具，未建立可检验的生成机制或忠实取证优势。#317 作为高信号安全范围排除，不用依赖解除防护的原实验作本窗正面证据；独立复核只谈行为测试不能认证内部能力消失。其余安全位号仍由非作者按非操作性边界抽核，不复制内容。
