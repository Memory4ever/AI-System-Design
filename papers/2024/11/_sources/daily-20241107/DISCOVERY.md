# 2024-11-07 Daily：来源与准入记录

窗口：2024-11-06 ～ 2024-11-06（Asia/Shanghai）。本次人工复查始于 2026-12-02 17:51 +0800；仅用本窗原始来源，不读相邻日报、Weekly 或 Catchup。

## 定点补证

- **低维 single-index ICL**：通过 [OpenReview 题名接口](https://api2.openreview.net/notes/search?term=Transformer%20Efficiently%20Learns%20Low-dimensional%20Target%20Functions%20In-context&content=title&limit=6) 得到 workshop 根 `hlcmJRzuUG`，`readers=[everyone]`，`odate=1720018526564`（北京 07-03）。同一摘要已明定非线性 single-index、共享秩 r 子空间与测试 prompt 长度，而非简单线性回归。NeurIPS 根较晚；不重计同核，亦未宣布稿件逐字相同。
- **视觉 token vs 模型规模**： [OpenReview 具名检索](https://api2.openreview.net/notes/search?term=Inference%20Optimal%20VLMs%20Need%20Fewer%20Visual%20Tokens%20and%20More%20Parameters&content=title&limit=5) 中 ICLR 根 `6VhDQP7WGX` `readers=[everyone]`、`odate=1728008565725`（北京 10-04），已明示同计算预算的两个自由度、极端单 token regime 与压缩接口，不从正式标题变化重算。
- **TripletCLIP**：[固定作者页](https://github.com/tripletclip/tripletclip.github.io/blob/4dff2f46d09a4c34a68bdcc69ca4886832c2f65f/index.html) 已含图文交替 hard negative 和相同工作量下的 SugarCrepe 对照；[原 commit](https://github.com/tripletclip/tripletclip.github.io/commit/4dff2f46d09a4c34a68bdcc69ca4886832c2f65f) `2024-10-28T00:07:25Z` 与同公开仓 GH Archive `PushEvent 00:07:32Z` 结合， 10-28 北京已经公开同核证据。NeurIPS 根 `ZfRGRK5Kxl` 本身是 11-06 向公众公开，不否定早工件；不能凭项目页证明全篇 PDF 同日公开。
- **TypeScore**：此前直取 v1 PDF/TeX 在有限下载内未达可读正文，随后由作者 PDF 分页恢复带 v1 标记的[首页](https://jiataogu.me/papers/sampaio2024typescore.pdf#page=1)、[Figure 1 与试验分母](https://jiataogu.me/papers/sampaio2024typescore.pdf#page=2)、[Table 2 与限制](https://jiataogu.me/papers/sampaio2024typescore.pdf#page=8)。这里只使用这些原件文字，不称全文附件已获取。

## arXiv 发布榜与主题入口

[arXiv 原 CS 榜存档](https://web.archive.org/web/20241106025624id_/https://arxiv.org/list/cs/new) 经 `curl --location` 取得完整 HTML（2,361,637 bytes），页眉为 `Showing new listings for Wednesday, 6 November 2024`。实解析 `New submissions` 396/396、`Cross submissions` 73/73、`Replacement submissions` 321/321，页面底部总数 790、单页 up to 2000，未缺分页。这是整个 CS 榜的三段完整性计数，**不是筛选量或候选量**。`20241106025624` 是 UTC 抓取时标，不是单篇发表时刻；2024-11-06 日榜按 [arXiv 晚 8 点 ET 公告](https://info.arxiv.org/help/availability.html) 与该存档约束到 11-06 北京日。单篇作者稿另用精确 `/html/<id>v1` 与当前 `/abs/<id>` 核身份、纠错/撤回/更早原件信号；不把提交时钟或后续版当该日公告。

实际主题定位，再以完整题摘判断贡献（明晰范围外只题名即可），重复 ID 合并。定位表达只负责缩小榜单，不负责决定采用：

| 路由 | 实际定位与停止线 |
| --- | --- |
| 模型/训练（`cs.CL/LG/AI`） | Transformer、attention、state space、MoE、LM/LLM、pre/post-training、微调/蒸馏、tokenization、decoding、context、reasoning、preference；补看正文不以 LLM 字样命名的 ICL 理论、可证伪局部结果与激活/校准。止于 11-06 榜新条目、交叉列；替换只检实际修正信号。 |
| 多模态/物理（`cs.CV/RO/AI`） | multimodal、vision-language、visual token、diffusion/flow、生成、world models、具身与 robot policy；补查表示学习与无动作标签的视频先验。仅机器人任务换域、科学应用、通用视觉预测不展开。 |
| 训练与推理系统（`cs.DC/AR/PL/OS/PF`，定点补 `cs.LG/CL/MA`） | GPU、kernel、model state、CXL/内存、compiler、collective、distributed、serving/inference、quantization、profiling、scheduler 与硬件协同。新/交叉除标题定位外用摘要起首补检，出现 DeepContext、CXL survey、CE-CoLLM、SpiDR、Photon；DroidSpeak/TokenSelect 从 Agent/模型补回。一日单榜止步。 |
| Agent/评价/检索（`cs.IR/MA/AI/CL`） | retrieval/RAG、agent、planning、tool use、verification、claim decomposition、hallucination、benchmark/grounding；考察信息流、事实判断或 evaluator 边界，排除领域流程拼装。 |

替换段只检查显式 `withdraw/erratum/corrigendum/(minor) correction/substantial overlap/incorrect/retract` 与类似公告。`2210.13512` 为 ICML 2023 Mixup 多视图特征稿，榜内说明 “minor corrections”，未见改变原有结论的说明；`2402.06952` 是撤回的量子线路串扰稿（范围外，不评分），`2410.10758` 是校正 precision/recall 的心律医疗分类（范围外），`2306.03045`、`2312.10061` 是博弈逻辑/形式语言重叠提示，`2403.09918` 为通用域适应目标检测重叠提示。具体与当日拟入选相关的去重/反证另见下文。不将未单列为修改说明的版本号变化当贡献，不逐版或遍历旧稿。

## 代表性题摘处置与停点

| 材料 | 题摘语义与处置 |
| --- | --- |
| [2411.02429 IdeaBench](https://arxiv.org/abs/2411.02429v1) | 从文献与引用模拟科研创意，GPT-4o 对新颖/可行等指标排序；目标是科学发现任务，不从评价节点重新引入 AI for Science。 |
| [2411.02464 You are out of context!](https://arxiv.org/abs/2411.02464v1) | 几何形变、协方差/KDE 等在文本与健康示例上的漂移指标，并未改变 LLM 上下文/serving 设计；标题 `context` 只作定位。 |
| [2411.02476 finance SFT](https://arxiv.org/abs/2411.02476v1) | 四个训练和三个域内未见任务，微调与模型合并对金融分类的 recipe；未给超出所测领域迁移的设计约束。 |
| [2411.02530 quantization survey](https://arxiv.org/abs/2411.02530v1) | 汇总理论、实现与已有量化结果，没有同条件新测取舍或纠错信号。 |
| [2411.02814 CXL guide](https://arxiv.org/abs/2411.02814v1) | 总结多种 CXL 编程、拓扑及性能设定；未显示一个针对主线训练/推理 workload 的新可比优化边界。 |
| [2411.02854 SpiDR](https://arxiv.org/abs/2411.02854v1) | 稀疏脉冲神经计算与事件感知 accelerator；并非基础模型执行或物理 action interface。 |
| [2411.02408 Pro-Pilot](https://arxiv.org/abs/2411.02408v1)、[2411.02617 TeleOracle](https://arxiv.org/abs/2411.02617v1)、[2411.02832 PersianRAG](https://arxiv.org/abs/2411.02832v1) | 分别在情绪劳动、电信问答、波斯语知识应用落地；应用有效性或区域资源不等检索/Agent 宿主机制增量。 |
| [2411.02674 Wave](https://arxiv.org/abs/2411.02674v1) | 复数幅相表示有新形状，但证据只支持单层特定文本分类；与 BERT 架构、预训练、预算并变，不支持所声称的一般语言建模或序列混合替代。 |
| [2411.02914](https://arxiv.org/abs/2411.02914v1)、[2411.02992](https://arxiv.org/abs/2411.02992v1) | 自动驾驶生成/世界模型综述未展示新状态或动作条件优化；推荐只验证既有多模态基座的场景适配。 |
| [2411.02669](https://arxiv.org/abs/2411.02669v1)、[2411.02902](https://arxiv.org/abs/2411.02902v1)、[2411.02785](https://arxiv.org/abs/2411.02785v1) | 仅识别题摘的安全信号（攻击迁移、成员隐私和对齐脆弱性），不留操作步骤、复现脚本或攻击优化；报告不由攻击题摘签发安全保证。 |

## 较早公开、候选日期与材料限制

- [PVDR arXiv v1](https://arxiv.org/abs/2411.03169v1) 与 [ECCV 2024 同方法会议稿](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10552_ECCV_2024_paper.php) 重合；[会议 09-29 至 10-04](https://eccv.ecva.net/Conferences/2024)，11-06 arXiv 不再当首次公开。没有本窗正文差量信号，不追旧全文。
- [MUN 2411.02446v1](https://arxiv.org/abs/2411.02446v1) 当前管理提示和当日榜都指出与 [CE² 2411.01396](https://arxiv.org/abs/2411.01396v1) 有大量文字重合。二者的题摘本身分别提出 replay 子目标过渡建模（MUN）和依当前 policy latent reachable cluster 的边缘探索（CE²），不单凭提示合并为同一个事件；会议信号与具体贡献须分开判断。
- [Photon 2405.10853v3](https://arxiv.org/html/2405.10853v3) 的 7B 和前置训练说明在 10 月版本而非 5 月 v1。11 月系统论文的作者回顾页给出 `05 November 2024` 并已写后续录用，不是能确定 11-05 北京自然日全文发布的实时原件；本次依当日榜只采 §3–5 中的系统分工/链路对照差量。
- [OpenReview](https://openreview.net/) 仅有身份信号触发：02544 的较早匿名同机制材料；02545 的 10-28 项目仓更新和会项；03312 匿名同核心与现标题差异；03177 的同核 NeurIPS 录用稿。各案实际 URL 与可接受重开证据见[日报 §5](../../07/README.md#5-缺口与下一步)，无按需全站扫描。

## 官方来源历史窗口补查

官方网站主题切片与 domain 日期窄查只用于定位原件，不将当前模板/论坛或搜索结果页当出版证据。实际执行以来源清单顺序（并发执行独立查询）；使用 `November 6, 2024` / `Nov 6, 2024` / `after:2024-11-04 before:2024-11-08` 与 model/training/agent/inference/multimodal 或各源项目名交叉。后者是检索窗口，不改变北京时间归属，结果若跳出当日不记录成来源命中。

| 来源 | 入口与实查停止点 |
| --- | --- |
| OpenAI / Anthropic | OpenAI Research/news 与 `/index` 窄查只返回社区/较晚材料，停在具名官方技术发布；Anthropic Research 无 2024 段，查到[官方退役记录](https://platform.claude.com/docs/en/about-claude/model-deprecations)，保留 09-04 通知、11-06 停用而不作为发布。 |
| Google / Meta | DeepMind 研究与 Blog 当前段、Google Research 发布目录/`year=2024` 日期尝试、窄域搜索；Meta FAIR 研究页、官方 `ai.meta.com/blog` 窄窗检索，无可读的完整旧日批。仅对具体公告的存在性停步；不查用户暂停的 Google/OpenReview 家族。 |
| Qwen / DeepSeek / Moonshot | [Qwen 历史页](https://qwenlm.github.io/page/5/)及 [Coder 11-12](https://qwenlm.github.io/blog/qwen2.5-coder-family/)、[Turbo 11-15](https://qwenlm.github.io/blog/qwen2.5-turbo/)、[QwQ 11-28](https://qwenlm.github.io/blog/qwq-32b-preview/)止于当月段；DeepSeek API updates 与[V2.5 09-05](https://api-docs.deepseek.com/news/news0905/)，现代型号透明中心不作历史全记录；Kimi Blog 与发布记录、MoonshotAI GitHub 查模型/长上下文/Agent 关键词，旧目录不可读。 |
| 腾讯混元 | 用户暂停整源和相关不可拆材料，不运行查询。 |
| Z.ai / ByteDance Seed | 智谱 Research 首查、2024 站内及旧 THUDM 项目日期线索；Seed 官方 Research/public_papers+研究窄查，作者单位可在 [SuperClass v1](https://arxiv.org/html/2411.03313v1) 核到 ByteDance Research，不重计。 |
| 百度 ERNIE / Xiaomi MiMo / MiniMax | 文心中文技术入口回当前首页，ERNIE 原仓当前重点为 4.5；小米首代 [MiMo](https://github.com/XiaomiMiMo/MiMo) 2025 发布，本条历史不适用；MiniMax 英中 Blog 与官方仓窄窗模型、架构/生成入口，无可见旧日批，较晚 MiniMax-01/技术大模型不算 11-06。 |

原始定位在上述单日榜和机构主线上停。摘要比较、证据限制和 Books 处置均以[日报 §3–§5](../../07/README.md#3-候选与判断)为维护入口，不另把重复来源加成新候选。技术证据只指导模型与系统设计，不包含攻击、临床、生成病原、现实暴力或规避操作。

## 日级去重补获：三项 NeurIPS 同核心原稿

由 12-10 arXiv v1 的正式出版线索定点重开本窗：[OpenReview 标题 API](https://api2.openreview.net/notes/search?term=Efficient%20Scalable%20and%20Generalizable%20LLM%20Fine-tuning%20by%20Structured%20Sparsity&content=title&limit=6) 返回 S²FT 投稿 `lEUle8S4xQ`（`readers=[everyone]`，`odate=1730873955921`，北京时间 `2024-11-06T14:19:15.921+08:00`），并指向[原件](https://openreview.net/pdf/763f00c00a16031639982f402b7a01b159cb473e.pdf)。[`odate` 字段](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public)是首次公开；`cdate` 与 `pdate` 不作替代，DBLP 的年份占位不计。作者、成对置换和局部反传与[正式会议原文](https://proceedings.neurips.cc/paper_files/paper/2024/file/6e3b9fb0c0c56cf6e1ee61e6a068fca4-Paper-Conference.pdf)及后发 arXiv 同核，未见 12 月有独立新机制；平台 note 的公开时间不被声称为当前 PDF 每个排版字的落盘时间。

12-09 arXiv 的第二条定点线索：[Neuro-Symbolic Data Generation 标题 API](https://api2.openreview.net/notes/search?term=Neuro-Symbolic%20Data%20Generation%20for%20Math%20Reasoning&content=title&limit=6)返回 `CIcMZGLyZW`、`readers=[everyone]`、`odate=1730873924067`（北京 `2024-11-06T14:18:44.067+08:00`），原附件路径直取 403。以公开 note 题摘和[同核心正式卷稿](https://proceedings.neurips.cc/paper_files/paper/2024/file/29d319f7c1513c9ecd81d3a6e9632a6e-Paper-Conference.pdf)核主方法；不声称取回附件原始字节。不按 12 月 arXiv 再积分。补查限具名家族，原日期和其余材料不动，不扫整届会议。

12-12 arXiv 的独立线索：[SRDS 精确题名](https://api2.openreview.net/notes/search?term=Self-Refining%20Diffusion%20Samplers%20Enabling%20Parallelization%20via%20Parareal%20Iterations&content=title&limit=6)返回 `XHWkHFWi3k`，`readers=[everyone]`、`odate=1730873954402`（北京 `2024-11-06T14:19:14.402+08:00`）。原附件 `/pdf/f3027e409105679c2ff8905ad7351a1f5ec1463a.pdf` 返回 403；同作者[正式 NeurIPS 正文](https://proceedings.neurips.cc/paper_files/paper/2024/file/09d320a5b92d74bbde3d0c4f52e680a9-Paper-Conference.pdf) §3/4、Table 1–3 与完整公开题摘的粗解、并行细解及串行回收同核心。用正文作技术依据，不推断旧附件逐字等同；后到 arXiv 不再计。
