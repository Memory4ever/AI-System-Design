# 2025-03-01 Daily：机构来源 B

- 窗口：`2025-02-28` 北京时间；UTC `[2025-02-27 16:00, 2025-02-28 16:00)`。检查于 `2026-12-02` 北京时间约 09:30–09:39 执行。
- 范围：智谱、字节 Seed、百度文心、小米 MiMo、MiniMax 的模型架构、训练/推理、生成与 Agent 研究；不纳入 AI for Science，不从 Weekly 倒推，未使用 Catchup。仅交付来源、作者证据和处置建议，不是独立复核或书稿验收。

## 来源覆盖与停点

| 来源 | 实际检查范围 | 结果及缺口 |
| --- | --- | --- |
| SRC-TENCENT-HUNYUAN | 遵照既有用户停查 | 零访问、零检索、无替代来源；不作覆盖或候选判断。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 网页提取超时，直接读取公开 HTML 成功；按同页脚本的“查看更多”分支读取 [第 2 页](https://www.zhipuai.cn/zh/research?page=2)。第 1 页尾为 2025-12-09，第 2 页尾为 2025-12-07，已无加载按钮。实际核对 [中文新闻](https://www.zhipuai.cn/zh/news?page=1) 首屏，相关历史区间从 2025-08-25 跳到 2024-12-30；[Z.ai 发布说明](https://docs.z.ai/release-notes/new-released) 所见也是近期模型；旧开放平台变更入口跳转为 [平台介绍](https://docs.bigmodel.cn/cn/guide/start/introduction)。 | **受阻（历史目录）**。新闻日期跳跃不填补论文目录。查过 [zai-org](https://github.com/orgs/zai-org/repositories) 并定点回查项目原件；以 `GLM / CogView / AutoGLM / GLM-PC` 与 `2025-02-28 / 2月28日` 对智谱官网及开放平台作补检。2025 年 Research 原 URL 年度 CDX 无成功捕获，更宽的 2–3 月主域查询超时。现未恢复跨窗论文/发布目录；所见项目不构成当日零命中。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 首屏不给出旧目录；沿 [Publications](https://seed.bytedance.com/en/public_papers) 官方客户端读出分页接口，按 2025 年、日期倒序核对论文和 Blog，具体见下。查 [ByteDance-Seed](https://github.com/ByteDance-Seed) 并点查 FlexPrefill artifact。 | **目录已检查；具名修订受阻**。论文目录当日 1 条，为 FlexPrefill 收录；Blog 当日未列。已恢复更早同家族公开依据与当日修改信号，尚缺修改前精确正文以判实质增量。 |
| SRC-BAIDU-ERNIE | [登记的旧 Blog URL](https://ernie.baidu.com/blog/zh/) 当前返回首页；点“研究”进入 [中文目录](https://ernie.baidu.com/zh/research/)。直接读取 18 个 `article-card`，最旧 2025-06-30；[页面模块](https://ernie.baidu.com/_astro/home.6StgHxRL.js) 显示“查看更多”消费现存 DOM 卡片，不请求历史后页。回放 [2025-06-30 原 Blog HTML](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)，正文目录当时仅有 06-30 的 ERNIE 4.5 开源项；沿其 JSON 索引链接恢复 [11-03 版](https://web.archive.org/web/20251103000041id_/https://ernie.baidu.com/blog/zh/index.json)，六项中四篇文章，仍止于 06-30。旧 HTML 路径 2025 年 200 快照还见 09-27 和 11-03，没有目标窗之前的可见快照。 | **部分恢复，历史缺口保留**。当月 [千帆平台更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025%E5%B9%B42%E6%9C%88) 读完 2025 年 2 月表，最晚 02-27；另一个“2月28日”是 **2024** 年响应头文档变更。[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 所见是 4.5 开源事件，不补当日 Blog。定向追到 02-28 的百度定档信号，未取得当时官方公众号原帖。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/) 与 [作者仓库](https://github.com/XiaomiMiMo/MiMo) 用于确认发布线；以 [小米集团一季度业绩公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 中业务回顾的首款、首次推出月份为边界。 | **不适用（MiMo 公开项目尚未推出）**。官方披露 2025 年 4 月推出首款开源大语言推理模型 Xiaomi MiMo；[作者 Base 工件历史](https://huggingface.co/XiaomiMiMo/MiMo-7B-Base/commits/main) 在 04-29/30 显示建库和权重初始化，[技术报告](https://arxiv.org/abs/2505.07608v1) 更晚。只限定注册的 MiMo 公开研究线，不推论小米未做内部模型研发或无其他 AI 研究。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog) 的研究卡片到 2025-10-27；[中文 Blog](https://www.minimaxi.com/blog) 跳转 minimax.cn，[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 跳转 Code Research，所见为后来的条目。当前 [News](https://www.minimax.io/news) 的公开 HTML 未提供历史列表，英文 sitemap 只给少量近期 News/Blog 链接；中文 Blog 2025 年精确 URL 的 CDX 空。旁查 [MiniMax-AI](https://github.com/orgs/MiniMax-AI/repositories)，以及官方站内域名限定 `Image-01 / MiniMax-01 / speech / video / 2025-02-28`。 | **部分恢复，历史缺口保留**。实际读到窗前、窗后中文 News 快照和当日英文 Image-01 公告，目录恢复详见下文。确认一条当窗公告通过身份与日期核验，但未过贡献筛选；不以它关闭其余历史报道面的缺口。 |

## Seed：目录核验与 FlexPrefill

### 目录停点

论文首屏 HTML 的 `window._ROUTER_DATA` 含 `article_list`、`has_more`、`total`；[官网页面脚本](https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/flow/ai_official_website/88329/static/js/main.be78e076.js) 证实列表请求使用 `page_token=offset`，计数 20。以 `x-tt-locale: US` 查 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=true&count=20&page_token=60) 和 [Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=true&count=20&page_token=20) 的官网分页，不将所经宽列表逐项入池：

| 列表 | 已请求 offset | 目标窗口附近的实际边界 |
| --- | --- | --- |
| Publication，`article_type=1` | `0,20,40,60,80` | 总数字段 94；offset 60 返回 15 条，UTC 首尾 03-19 16:00、02-24 16:00。offset 80 进入 02-16 16:00 之前，`has_more=false`，未把总数字段当成功取到的条数。 |
| Blog，`article_type=2` | `0,20,40` | 总数字段 45；offset 20 返回 18 条，跨 06-17 16:00 至 02-11 16:00 UTC，窗前后相邻的可见研究 Blog 是 02-25 BFS-Prover 和 03-04 SuperGPQA；offset 40 `has_more=false`。 |

[FlexPrefill 详情](https://seed.bytedance.com/en/public_papers/flexprefill-a-context-aware-sparse-attention-mechanism-for-efficient-long-sequence-inference) 标 2025-02-28，列表 `PublishDate=2025-02-27T16:00:00.000Z`，两者仅证 Seed 目录标示日，页面链接是 arXiv。边界对照：[TC-MoE](https://seed.bytedance.com/en/public_papers/tc-moe-augmenting-mixture-of-experts-with-ternary-expert-choice) 03-01 目录日（UTC 02-28 16:00，正好被上界排除）；Comet 和 SuperGPQA 的目录日均为 02-27（UTC 02-26 16:00）。这些只用于验证分页与日期换算，不把各自的论文首公开日由目录倒推。

### FlexPrefill：事件分离

- **家族**：Lai、Lu、Luo、Ma、Zhou；OpenReview 根帖 `OfjIlbelrT`，ICLR 2025 Oral，[会议成稿](https://proceedings.iclr.cc/paper_files/paper/2025/file/03645743ea35690f30d795d6bac149a5-Paper-Conference.pdf)，arXiv `2502.20766`。非三个候选。
- **早于本窗的同核发布**：[2025-03-16 抓取的 OpenReview 历史原页](https://web.archive.org/web/20250316035527id_/https://openreview.net/forum?id=OfjIlbelrT) 明写 Published 22 Jan 2025 / Last Modified 28 Feb 2025；内嵌 `__NEXT_DATA__.props.pageProps.forumNote` 为同一 ID、`readers=["everyone"]`、`pdate=1737562215342`（2025-01-22 16:10:15.342 UTC，北京 01-23 00:10:15.342）、`odate=1728008565725`（2024-10-04 02:22:45.725 UTC；且有 `citation_online_date=2024/10/04`）。结合 [ICLR 2025 作者指南](https://iclr.cc/Conferences/2025/AuthorGuide) 的早期公开讨论，10-04 是更早开放线索，尚未取得该日正文，不认定为精确首公开。至少 01 月已有公开家族，不以网页所示 01-22 取代带时区字段，也不把 03-16 抓取日当成发布日。
- **本窗修改信号**：同一快照显示 `version=2`，`mdate=tmdate=1740724797376`，即 UTC 02-28 06:39:57.376、北京时间 02-28 14:39:57.376；邀请记录包括 Rebuttal Revision 和 Camera Ready Revision，当前指向 [PDF hash edab632a…](https://openreview.net/pdf/edab632a2af3db247483aa2ac696e374a2894aa9.pdf)。仅凭 note 修改时刻和邀请集合不能判差异或精确修订公开时刻。当前 forum 和 hash PDF 出现验证页，API 返回 403；[Revisions](https://openreview.net/revisions?id=OfjIlbelrT) 公开提取只有 Loading；版本页 CDX 无 2024–25 的 200 记录，根帖与通用 PDF 的最早 200 回放均为 03-16，无法从这些把修订前和修订后分开。作者 [GitHub](https://github.com/ByteDance-Seed/FlexPrefill) 可见，但 [Releases](https://github.com/ByteDance-Seed/FlexPrefill/releases) 未取得当日 release 原件，提交日期也不等同公开 artifact 日期。
- **arXiv v1 公告为 2025-03-03，不在本窗**：[官方 CS 原榜回放](https://web.archive.org/web/20250303032139id_/https://arxiv.org/list/cs/new#item175) 题头 Monday, 3 March 2025，New #175 精确命中 `2502.20766`，链接版本为 v1；此前 [同一路径 03-03 02:43 UTC 抓取](https://web.archive.org/web/20250303024350id_/https://arxiv.org/list/cs/new) 仍显示 Friday, 28 February 2025，且无该 ID。独立时序交叉证据：[Submission history](https://arxiv.org/abs/2502.20766v1) 唯一 v1 为 Fri, 28 Feb 2025 06:34:53 UTC（纽约 Fri 01:34:53 EST）；[2025-01-06 版日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 最早 Sunday 20:00 EST，即 03-03 01:00 UTC；[精确 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2502.20766) 为 `version=1`、`arxiv.content`、`findable`、`registered=2025-03-03T03:02:09.000Z`。两界同在北京时间 03-03，与原榜一致；ID 的月份前缀不覆写原榜。抓取时间、提交时间和 DOI 注册时间均不当成实际公告时刻。未见 arXiv 撤回或纠错标签。

### 作者必要证据与 Books 提案

- **贡献命题**：固定模式/固定预算容易错配不同输入和不同 head；[精确 arXiv v1](https://arxiv.org/html/2502.20766v1#S3) §3 式 (2)–(3)、Algorithms 1–4 用末尾 query block 的 QK 当探针，比较池化估计和从该子样本真实 QK 汇总的块分布。小 JS 距离才走逐 query block 的近似打分，否则走由代表 query 扩展的 Vertical-Slash；两条路径再按累计注意力质量选索引。系统增量是将**模式选择和计算预算**都变成请求/head 的运行时决策；不是首创动态稀疏，也不是全序列真实 dense mass 保证。
- **证据**：[同版本 §4](https://arxiv.org/html/2502.20766v1#S4) 的 RULER / InfiniteBench 对照 dense FlashAttention、MInference、StreamingLLM。单张 A100 80 GB，PyTorch/FlashAttention/Triton，block=128，代表 query 为最后 128 个，默认 `tau=0.1`，模型间 `gamma` 不全相同；保留首尾 key block、至少 1024 tokens。Appendix C Table 3 的 Llama-3.1-8B-Instruct 在 RULER 128K 输入、`gamma=0.95` 下平均单次 attention 调用 271.07 ms、dense 658.83 ms，但 MInference 为 215.53 ms；`gamma=0.9` 为 185.75 ms，跨长度平均分从 89.18 降为 88.38，dense 88.70。Appendix E Table 5 列出 Llama 128K 的 `gamma=0.6` 仍有更高算子加速，但该长度分数为 62.02（dense 78.13）。Table 2 Yi 的均分低于同表 dense 与 MInference。结论只支持按负载调预算，不支持同阈值普遍占优。
- **反证与边界**：§4.3/F 使用固定预算、禁用 Query-Aware 或改变 `tau`、最低预算、代表 query 等对照；更激进的阈值和索引近似不都获益。Appendix G Figure 6 分列代表 attention、模式搜索、索引构建、稀疏执行，短输入的非 attention 开销更难摊销。所报不是请求 TTFT、服务吞吐、KV 缩容或任意 chunked causal 路径的等价证明。该比较的精度/量化、输出长度、服务 batch/concurrency 与 SLO：Not Disclosed 或非该算子实验对象。未运行 artifact，也不以当代仓库验证历史版本。
- **处置**：上述是对现可读作者稿的必要证据，不把可见成稿当作 02-28 的增量证明。**当窗候选暂不计、修订保留、Books 暂缓**；分数不赋给未证实的修订，亦不重计家族。若取得两份公开精确正文或作者逐项 changelog，则比对 §3/§4 及 Appendix C、E–G；如只是 camera-ready 排版、署名或未改变结论的发布，则关闭当窗事件。若证出实质变化，唯一 owner 建议为 `INFER-PREFILL`，[Ch43 Sparse Prefill](../../../../../books/part-05-inference-system/43-prefill.md#sparse-prefill少算-attention-之前先要付出-selection-cost) 已覆盖 Top-p 代理质量、head/segment 条件分支、selection/index 净成本及 dense 回退；只考虑补「代表 query 诊断何时值得切换 selector」的实证和反例，不复制 Ch14 模型语义或 Ch22 历史状态，不把 Vertical-Slash 回退写成 dense fallback。

## 百度文心：预告与上线隔离

定点补检查询 `文心大模型4.5 / ERNIE 4.5 / 3月16日 / 2月28日` 后，[当日 IT之家](https://www.ithome.com/0/834/359.htm) 与 [澎湃报道转载](https://finance.sina.com.cn/jjxw/2025-02-28/doc-inemzitm5643148.shtml) 指向百度官方公众号的 02-28 定档。两者只作线索：没有恢复该帖的官方 permalink/原始公开稿，故不把二手转述当成当日技术证据；停在现存 Blog、旧目录回放、千帆月份表及日期/标题检索。定档及“原生多模态、深度思考”若确为预告，亦未提供可改变设计判断的机制、对照或实现，不列候选。重开只需百度原帖或保留原作者、日期和内容的同期原页回放；只有其中含实质技术增量才启动证据审阅。

已核 [百度公司正式发布稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)、[百度千帆官方社区](https://qianfan.cloud.baidu.com/qianfandev/topic/685763) 和 [公司 Q1 披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)：**3 月 16 日** ERNIE 4.5/X1 发布，与当日预告不是同一事件；[6 月 30 日开源稿](https://ernie.baidu.com/zh/research/posts/ernie4.5/) 亦不同。二者不上移到本窗。

## MiniMax：Image-01

- **实际历史恢复**：[2 月 14 日中文 News](https://web.archive.org/web/20250214150156id_/https://www.minimaxi.com/news) 到 [3 月 7 日快照](https://web.archive.org/web/20250307185309id_/https://www.minimaxi.com/news) 是目标日两侧的 200 回放。2 月快照正文链接可见 MiniMax-01、T2A-01-HD、S2V-01；3 月快照出现 Image-01 的旧平台文档导航和导演级视频公告。旧 [Image-01 平台文档 3 月 6 日快照](https://web.archive.org/web/20250306100343id_/https://platform.minimaxi.com/document/vffrKguXhEQoELeH2hVECJnd?key=67b03bdcdd0f18b80647241a) 仅动态外壳；[3 月 3 日英文详情回放](https://web.archive.org/web/20250303201507id_/https://www.minimax.io/news/image-01) 在导航有该项目链接，也未保留详情正文。两侧只能证明这些可见边界，不能据 HTML 外壳宣称完整历史列表。中文 Blog/旧 News 到期覆盖重开条件：取得近窗官方动态列表正文、带日期的历史公告/RSS 或同内容的官方页面快照；只复查相关模型主题。
- **已核验事件，2025-02-28**：[英文 Image-01 公告原件](https://www.minimax.io/news/image-01) 标注 `2025.02.28`，读完发布说明及 High-Batch Efficiency、Ultra Accessibility 段。记录官方公开公告，不把第三方目录声称的 02-15 当证据，也不声称已排除更早的分区可用性。公告将 Image-01 称作 MiniMax 首款文生图模型，称 API 已上线、每请求最多 9 图；[官方 API 文档](https://platform.minimax.io/docs/api-reference/image-generation-t2i) 核实 `image-01` 和 `n` 的接口身份，不将当前文档参数倒投为 02-28 当时版本。
- **初筛排除，不评分**：多图请求上限不是 GPU batching 或可比吞吐证据。公告未披露生成架构、调度策略、对照、质量协议和测量负载，示例与成本宣传不足以改变多模态生成或 serving 设计。相关节点 `MULTIMODAL-GENERATIVE-PARADIGMS` 只有主题映射；不上候选表，不进入 Books。若后续找到同事件的作者技术报告或可比性能原件，仅重开该事件。

## 智谱与交接

智谱定点边界：[官方沿革](https://www.zhipuai.cn/zh/about) 提供 2024-12 GLM-Zero Preview 和 2025-03 AutoGLM 沉思里程碑；[CogAgent 官方新闻](https://www.zhipuai.cn/zh/news/76) 是既有 GUI 线，[CogView4 项目公告](https://github.com/zai-org/CogView4#project-updates) 明写 03-04 Diffusers 版发布。上述均不替代 02-28/相邻周的 Research 正文列表。保留恢复条件：带当时日期和机构归属的 Research/中文发布目录、可分页的历史 feed 或具名作者原件；暂停扩大搜索范围，不要求访问未分配来源。

本分片无已证实可直接加入报告候选表的增量；这不是“当日无候选”或“覆盖无遗漏”。交接复核重点：FlexPrefill 修订信号与首公开/归档分离、Image-01 的当窗排除、MiMo 不适用的证据范围、其他历史目录覆盖缺口。未宣称独立复核通过，未改日报、Books、索引或状态。
