# 2025-02-18 Daily：当日来源与筛选

窗口：北京时间 2025-02-17。记录时间：2026-12-02T15:32:05+08:00；主题筛选与原文复读分批完成。仅由本窗原始来源向下筛选，不用旧日报、周报或 Catchup 组候选。

## 入口、查询和停止位置

| ID | 实际入口与回溯范围 | 结果及停止点 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)，按官方域检索 `February 17 2025 model training research` 及中旬模型评测；核对 [SWE-Lancer](https://openai.com/index/swe-lancer/) 的官网刊发日 | 查到相邻 02-18 官宣，窗外；不按搜索结果时间或 arXiv 提交日搬移 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和官方模型、Agent 可靠性检索按 02-14–02-21 邻窗定位；与 [3.7 Sonnet/Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet) 日期对照 | 02-24 属窗外；当前索引并非完整 2025 日档，不声称未知历史无命中 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Pubs](https://research.google/pubs/)；`February 2025 Gemini model`、`research model reasoning LLM after:2025-02-14 before:2025-02-21` 定点核官方页面 | [02-05 Gemini 2.0](https://deepmind.google/blog/gemini-2-0-is-now-available-to-everyone/) 窗外；Science 暂缓，具名用户暂停对象不查；不按现行年度列表扫历史 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[News 回溯](https://ai.meta.com/blog/?page=6)，`FAIR model generative February 2025` 只看主题相交的公告 | [02-07 FAIR](https://ai.meta.com/blog/machine-intelligence-research-new-models) 窗外，QAdA 合作原稿 2502.09647v1 与 arXiv 合并 |
| SRC-QWEN | [历史官方 Blog](https://qwenlm.github.io/blog/) 最新目录不能作当窗证据，定点开 [2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)、[Max](https://qwenlm.github.io/blog/qwen2.5-max/)、[QwQ-32B](https://qwenlm.github.io/blog/qwq-32b/) 的日期 | 分别 01-26、01-28、03-06；未获本窗独立工程事件；不把 LaRA 模型选择算 Qwen 发布 |
| SRC-DEEPSEEK | [Transparency Center](https://www.deepseek.com/en/transparency/)、[Research & News](https://www.deepseek.com/en/news/)，模型/发版日期；`February 17 2025 DeepSeek FlashMLA DeepEP` 只查可核技术事件的线索 | 核到 [R1 01-20](https://deepseek.com/en/news/deepseek-r1/) 与非 02-17 的开源周线索，没有把普通仓库活动升格为触发 |
| SRC-MOONSHOT | [历史平台 Blog](https://platform.kimi.com/blog) 直接看到 02-17 [Kimi Latest](https://platform.kimi.com/blog/posts/kimi-latest) 与 02-19 MoBA；[changelog](https://platform.kimi.com/blog/posts/changelog#2025年2月17日) 对照 | 同日两份官方说明是同一 alias 事件；消费端、开放平台稳定路径与未披露技术分开记，MoBA 的 02-18 作者原件和 02-19 博文均在窗外。不为了证明零变更回扫 GitHub 全仓 |
| SRC-TENCENT-HUNYUAN | 用户暂停，无入口访问或镜像替代核查 | 具名与不可隔离关联见正文 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查，[官方发布页](https://docs.z.ai/release-notes/new-released) 及 [GLM-4](https://github.com/zai-org/GLM-4) 核模型、代码主线；补 `GLM CogVideoX February 2025` | 只追公开历史说明的技术名称；没有取得当窗有日期的新机制；现行目录不作为零命中证明 |
| SRC-BYTEDANCE-SEED | [研究入口](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 及[官方论文分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=80&order_desc=true)（header `x-tt-locale: US`）。相邻 p60 末 02-25，p80 首 ID202 02-17，p80 余下覆盖向早日期至该次分页终点。技术博客用同 API `article_type=2`：US p20、CN p40 覆盖 02-12/02-25 两界 | 主线内定点核 ID202 `PublishDate=1739721600000`；[MagicArticulate](https://arxiv.org/abs/2502.12135v1) 题摘是静态 3D 资产的骨架和蒙皮，而非世界状态或行动生成。DataCite v1 `Submitted=2025-02-17T18:53:27Z`、`registered=2025-02-18T04:58:23.000Z`，限定 arXiv 公告于北京时间 02-18；目录日不是论文本身首公开。不查 AI4Science |
| SRC-BAIDU-ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/)、[研究目录](https://ernie.baidu.com/zh/research/)、[官方代码](https://github.com/PaddlePaddle/ERNIE)；`2025 2月 文心 4.5 ERNIE 2月17` | 相邻可确认研究与开源正文非本窗；不把后来的 4.5 报告/现行导航当历史结果全集 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[作者首代代码与发布记录](https://github.com/XiaomiMiMo/MiMo) | 2025 年 4 月后才出现 MiMo 首个公开模型；指项目入口的历史可用性，非断言小米没有其他研究 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog) 与 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)、[Image-01](https://www.minimax.io/news/image-01)，`February 2025 MiniMax-01 video model` 辅助找相邻模型事件 | 01 系列与 02-28 Image-01 非此窗；价格/产品通告无模型机制信号未扩开 |
| SRC-OPENREVIEW | 只有 Model Folding 具名日期触发，由 [ICLR 官方版面](https://iclr.cc/virtual/2025/poster/29387) 指向 [W2Wkp9MQsF](https://openreview.net/forum?id=W2Wkp9MQsF)；只取根稿日期 | Forum 浏览器校验、[API2 notes](https://api2.openreview.net/notes?id=W2Wkp9MQsF) 和 [API notes](https://api.openreview.net/notes?id=W2Wkp9MQsF) 当次未得公开根稿时间，保留 §5，不扫大会 |
| 表外：StepFun | [官方 Step-Audio release log 与 Model Summary](https://github.com/stepfun-ai/Step-Audio/blob/main/README.md)、作者模型入口及 [arXiv v1](https://arxiv.org/abs/2502.11946v1) 精确区分 | 02-17 是发布事件；同家族 arXiv 02-18 北京时间，不是同一日期字段；当前 README 亦把技术报告列为 02-17，但所给链接为该 arXiv 文档，不据此推原稿更早可读。Step-Video 读到 §4.3 关联不可隔离即停止，不读镜像 |

没有具体 MLPerf/HELM、JAX、TensorRT-LLM、llama.cpp 等重要发布/协议变化触发；不扩为每周源码与会议全站扫描。通用搜索只作上表的导航，不充当贡献或发布日期证据。

## arXiv：公告批次和日期

原件：[cs/new 20250218004725 UTC 快照](https://web.archive.org/web/20250218004725id_/https://arxiv.org/list/cs/new)，SHA-256 `afcfad58a54bdb9f6b83b7930b9424c19d24a448db96ce5fdd00e34c9a2d7ca0`。页头 **Monday, 17 February 2025**，364 New、46 Cross、300 Replacements，三组均显示总数，末位 #710，未翻无关归档。此前的 [20250217002749 UTC 快照](https://web.archive.org/web/20250217002749id_/https://arxiv.org/list/cs/new) 仍显示 Friday, 14 February；用以辨识列表切换，不把快照抓取时钟当公开时刻。

先按 `cs.CL/LG/AI/DC` 的语言及基础模型、训练/后训练、Attention/cache/量化、推理服务/加速、RAG 与 Agent，再按 `cs.CV/RO/AR/PL/OS/PF/IR/MA` 的模型表示/生成、机器人策略、kernel/内存/吞吐和检索/协作查漏；同义表达含 head/local context、lattice、storage/offload、multicast、budget、diffusion bridge、denoise、imitation、few/many-shot、taxonomy、process reward、retrieval 与 alignment。筛选在三个分段中截至最后一个相交主题条目；标题浏览补固定检索词漏项，相关或含糊才读完整摘要。替代版先看可核重要信号，不按标题强相关遍历所有版本；按 ID 去重同一发布。

[适用的 2025 arXiv 公告说明](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 将周日前一晚公告标在 Monday 列表。周日 2025-02-16 20:00 EST 对应北京时间 02-17 09:00，非对逐文发布时间的声称；Friday 14:00 EST 前提交的有关项在 Monday 公告可见。早提交迟公告的条目以此原始列表为直接依据，不由提交日期推当日已公开。以下交叉核各 DOI DataCite 原始 `.data.attributes.dates[]` 中 `Submitted/v1`、`.data.attributes.registered`，登记方 `.data.relationships.client.data.id=arxiv.content`，状态 `findable`；可用 [DataCite 精确 DOI 请求例](https://api.datacite.org/dois/10.48550/arXiv.2502.09922)。保留原字段精度，注册时间只是公告最晚界，不能用作实际公开时间。论文家族的更早作者正文另外判断。

| 公告 New 的精确身份 | Submitted/v1（UTC） | registered（UTC） |
| --- | --- | --- |
| [2502.09647v1](https://arxiv.org/abs/2502.09647v1) | 2025-02-11T00:04:32Z | 2025-02-17T02:45:22.000Z |
| [2502.09655v1](https://arxiv.org/abs/2502.09655v1) | 2025-02-12T04:43:02Z | 2025-02-17T02:45:33.000Z |
| [2502.09720v1](https://arxiv.org/abs/2502.09720v1) | 2025-02-13T19:11:40Z | 2025-02-17T02:47:05.000Z |
| [2502.09829v1](https://arxiv.org/abs/2502.09829v1) | 2025-02-14T00:07:02Z | 2025-02-17T02:49:41.000Z |
| [2502.09863v1](https://arxiv.org/abs/2502.09863v1) | 2025-02-14T02:16:48Z | 2025-02-17T02:50:31.000Z |
| [2502.09921v1](https://arxiv.org/abs/2502.09921v1) | 2025-02-14T05:19:46Z | 2025-02-17T02:51:57.000Z |
| [2502.09922v1](https://arxiv.org/abs/2502.09922v1) | 2025-02-14T05:21:48Z | 2025-02-17T02:51:58.000Z |
| [2502.09933v1](https://arxiv.org/abs/2502.09933v1) | 2025-02-14T06:05:12Z | 2025-02-17T02:52:15.000Z |
| [2502.09977v1](https://arxiv.org/abs/2502.09977v1) | 2025-02-14T08:04:22Z | 2025-02-17T02:53:20.000Z |
| [2502.09992v1](https://arxiv.org/abs/2502.09992v1) | 2025-02-14T08:23:51Z | 2025-02-17T02:53:41.000Z |
| [2502.10325v1](https://arxiv.org/abs/2502.10325v1) | 2025-02-14T17:34:28Z | 2025-02-17T03:01:55.000Z |
| [2502.10341v1](https://arxiv.org/abs/2502.10341v1) | 2025-02-14T18:02:37Z | 2025-02-17T03:02:18.000Z |
| [2502.10361v1](https://arxiv.org/abs/2502.10361v1) | 2025-02-14T18:42:07Z | 2025-02-17T03:02:47.000Z |
| [2502.10389v1](https://arxiv.org/abs/2502.10389v1) | 2025-02-14T18:59:36Z | 2025-02-17T03:03:29.000Z |

`2502.09992v1` 特别核对：作者[仓库当前 README](https://github.com/ML-GSAI/LLaDA/blob/main/README.md) 的 02-14 说明把上传与开源并列；author/committer clock 不能证明那个 commit 当刻已公开。[作者 demo 首次提交](https://github.com/ML-GSAI/LLaDA-demo/commit/c1798cd) 的 Paper 链接空白，树内未作为正文链接的 `static/pdfs/LLaDA_main_results.pdf` 经 PDF 文本提取只有一页结果表，不是论文主体；[02-17 commit](https://github.com/ML-GSAI/LLaDA-demo/commit/480fc92e47675d50358fe4a41b957f12ab89c89b) 才在 demo 中补 arXiv 链接与 BibTeX。[公开 Issue #1](https://github.com/ML-GSAI/LLaDA/issues/1) 标为 02-17 且当时仍询问权重，[作者 HF](https://huggingface.co/GSAI-ML/LLaDA-8B-Base/commits/main) 现有记录较晚。合起来采用 02-17 为最早可核同核心全文日；只有取得 02-14 有界时间且确已公开的同核心原文才局部重开，不把 Git 日期、结果页或上传动作当全文公开。

Step-Audio 论文 DOI `10.48550/arxiv.2502.11946` 的 `Submitted/v1=2025-02-17T15:58:56Z`（EST 周一 10:58）、`registered=2025-02-18T04:53:41.000Z`，两界落北京时间 02-18，和作者 release 事件分开。

## 代表性排除及局部恢复

| 主题或信号 | 身份 | 决定与依据 |
| --- | --- | --- |
| 名称误中 / 范围外 | 2502.09624、2502.09913、2502.10038 | Embodied 网络的新增在区块链传播，非行动/模型机制；AutoS²earch 针对工业危险源，不由命名推通用 Web evidence 机制；POI 为领域表示应用 |
| 项目相交但新贡献不足 | 2502.09670、2502.09645、2502.09903、2502.10177 | 评估综述/检查单和否定分类透视不建立修正性的对照；Ann Arbor 提概念与实现初报，所见不证明新的执行可靠性条件；STMA 的组合收益在 TextWorld 32 题，不把存储+图+critic 本身当额外执行语义 |
| 领榜/模型规模不替代原理 | 2502.09642、2502.09927、2502.10001 | 印度多语训练报告与轻量文档 VLM 以模型成品和设计组合为主，不能由跨模型分差归因单机制；专门 MCU 任务的压缩部署不代表通用语言生成承载 |
| 领域停点 / 敏感内容 | 2502.09767、2502.09858、2502.09838、2502.10173 | 前者发现了一般文本线索但证据混含阶段暂缓/敏感领域，未采用该家族正文、细节或指标；后者对应科学验证/医学或其他暂缓应用，不从 Agent/表示标题转入本窗 |
| 安全信号 | 2502.09723、2502.09782、2502.09809、2502.09974 | 不采用攻击复现、可操作工具链、成员检测步骤或自主发现攻击的工作流；只记录已存在的风险类别。环境/权限覆盖不等生产安全，不以排除宣称没有风险 |
| 安全修订信号 | [2502.08966v2](https://arxiv.org/abs/2502.08966v2) | 单独检查这次改版，不从版号作安全变化结论。v1/v2 的目标、假设、防御、评价及讨论 §§6–9 可读文本归一后相同；没有发现本次改版增加新防御约束，不重新收首次公开家族、不记录任何复现方法 |
| 撤回 | [2410.07062v4](https://arxiv.org/abs/2410.07062v4)、[2410.20856](https://arxiv.org/abs/2410.20856) | 官方页面的撤回/作者说明优先于题名，不列候选、不复现、不用作证据 |
| 正式会议重复线索 | [2502.10216v1](https://arxiv.org/abs/2502.10216v1) | 主题和设计可审，但首发根稿公开日未闭，放报告 §5；不拿 ICLR 接收、论坛爬虫日期或作者代码 commit 作为确定的早公开 |
| 重要修订信号 | [2411.15124v4](https://arxiv.org/html/2411.15124v4) | 榜单备注 405B 与附加分析，实际核 §8.1/Fig25 与 [01-30 已有官方发布](https://allenai.org/blog/tulu-3-405b)。新增编入相同规模、配方及所测收益以外的训练终止/配置细节，限该配方与算力，未把它作 405B 首发或新可迁移结论 |
| 重要修订入选 | [2311.02076v2](https://arxiv.org/abs/2311.02076v2)，Monday 列表 #434 | v2 明示新增语言模型对照，精确原文 Appendix D.3/Fig. 14 已支持受限训练诊断事实。v1 提交历史始于 2023，本窗仅记 replacement；报告 §4 已深入，不用 v2 提交日期作公开日期 |
| 用户暂停 | 2502.09650、2502.10248、Google/OpenReview FDruZlKWUb | 前两项出现关联且无法在现用结论中隔离的信号，即退出候选；具名条目未打开或补查。详见正文 §5 |

以上是人工语义筛选的代表分层，不是对 710 个公告项的逐一质量断言。日期未核实但贡献范围已明确不合的条目不追加日期请求；只有可能改变报告的真实信号才进入恢复列表。报告 §4 是各家族证据与 Books 结论的维护入口。
