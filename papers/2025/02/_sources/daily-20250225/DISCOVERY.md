# 2025-02-25 Daily：02-24 北京时窗的发现与筛选依据

本次检查起点 2026-12-02T16:01:43+08:00。窗口只含北京时间 2025-02-24，当前手工核验的时刻不参与日期归档。无本日旧稿；不从旧 Weekly 导入结果，不扫描 Weekly 来源。不打开腾讯混元全源、明确与之关联或不可隔离的材料及用户点名的 Google/OpenReview 单项；不找镜像。AI for Science 范围外；安全只采用能独立落在防御验收的边界。

## arXiv 公告原件与停止位置

- [官方 cs/new 的存档快照](https://web.archive.org/web/20250225000238id_/https://arxiv.org/list/cs/new)，页面自身标题 **Showing new listings for Monday, 24 February 2025**。Wayback 抓取 2025-02-25T00:02:38Z（北京 02-25）与官网公告日期标签不是一回事；按 02-24 公告纳入本窗，不根据投稿时间或抓取时间改日期。原件 2,223,341 bytes，SHA-256 e151157c322d9a11b6b801ba21be9248b0e456e032a555ad1029d2b7801b58aa。
- 页面显示 Total 752，New 409、Cross 57、Replacement 286，页容量 2,000，一页止于 item752。这里是原始榜单规模，不是人工筛选规模、候选分母或未完成队列。
- 以页面类别交集 + 标题同义词发现。CL/LG：大模型、attention/SSM/BF16/低位宽、KV、pretrain/post-training、推理 token、稀疏与 LoRA；DC/AR/PL/OS/PF：GPU/FPGA、kernel、计算近存储、并行、缓存 I/O、runtime、cold start、动态调度与性能；AI/IR/MA：reasoning/Agent、检索、约束生成、记忆、协作、评价；CV/RO：视觉与语言表示、diffusion、world model、动作控制／闭环。再补看 topic 标题中的 VLM/LLM、foundation model、speculation、retrieval/graph、scaling、benchmark、policy、technical report 与按批发现的变体。不是按关键词收录；对语义边界项读完整题摘并按原文语义判贡献。
- Cross 在同一页按 arXiv ID 与 New 去重，只补相关主题或已知线索（行业通用应用与 AI for Science 不展开）。Replacement 从同主题标题和更改/撤回信号中查到 exact revision；能明确排除的不恢复完整历史；对 AQUA、Cake、SWAN、DarwinLM 分别核旧稿只确定直接差额。当前官方 abs 页面轻量核版本、撤回、勘误，支撑正面判断的是日报 §4 的 exact version；不是把现行 abs 摘要默认还原为 v1。

## 机构与触发入口

| 来源 | 可复核查询边界、原字段与停点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/) 与 [RSS](https://openai.com/news/rss.xml) 的原字段：Disrupting malicious uses of AI 为 Fri, 21 Feb 2025 06:30:00 GMT；Deep research System Card 为 Tue, 25 Feb 2025 10:00:00 GMT；GPT-4.5 System Card 为 Thu, 27 Feb 2025 12:00:00 GMT。前后邻位只作边界，不拉入产品稿与科学应用。 |
| SRC-ANTHROPIC | [Research 同期快照](https://web.archive.org/web/20250224205347id_/https://www.anthropic.com/research) 实际解压 HTML 并读内嵌的 posts。首项 extended thinking 的 publishedOn=2025-02-24T14:38:00.000Z（北京 22:38）；下一项 Crosscoder Model Diffing 为 2025-02-20T23:50:00.000Z，已跨窗。核原 [同日说明](https://www.anthropic.com/news/visible-extended-thinking)、[原发布](https://www.anthropic.com/news/claude-3-7-sonnet) 与[随文卡片](https://www.anthropic.com/claude-3-7-sonnet-system-card)，同家族去重。发布页的 datePublished=2025-02-24T00:00:00.000Z 是日期标注，不能与说明稿的 publishedOn 混成精确模型上线秒。 |
| SRC-GOOGLE-AI | [DeepMind Blog p8](https://deepmind.google/blog/page/8/) 从 03 月到 02 月分组；[Publications p3](https://deepmind.google/research/publications/page/3/) 的可见边界跨 2025-03 和 2025-02；[Google Research 最近目录快照](https://web.archive.org/web/20250304044649id_/https://research.google/pubs/) 实际解压可见研究条目但不是 02-24 的按日查询，不能当连续覆盖。独立主线合著稿按 exact v1 核；不恢复指定暂停项的正文或索引变体。 |
| SRC-META-AI | [FAIR 当期快照](https://web.archive.org/web/20250224113901id_/https://ai.meta.com/research/) 解压可读，以精选研究链接呈现，无 02-24 按日分页；[Blog p6](https://ai.meta.com/blog/?page=6) 有 02-19 EgoMimic 与 02-28 应用，且夹旧内容，不当作连续研究史。K/V 量化合著稿另在 arXiv 核。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 的 QwQ-Max-Preview 为 Tue, 25 Feb 2025 02:00:04 +0800；因此原 [Blog](https://qwenlm.github.io/blog/qwq-max-preview/) 即便按其页面口径标 02-24，也不进入北京当窗。 |
| SRC-DEEPSEEK | [现行 News](https://www.deepseek.com/en/news/) 经作者 [Open-Source Week](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week) 找到 Day 1。[初树](https://github.com/deepseek-ai/FlashMLA/commit/414a2f3eedeb5ad3c4a6e89d8641e059519cacc9) author 2025-02-21T14:31:27+08:00，committer 2025-02-24T09:20:23+08:00；[外部 issue #1](https://github.com/deepseek-ai/FlashMLA/issues/1) createdAt=2025-02-24T01:36:14Z，结合官方 Day 1 定日。证据冻结初树，后续功能、非初始 dtype 及 Day 2–5 不是该发布。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 近窗 03-03 Muon / 02-19 MoBA；[Moonlight PR #5](https://github.com/MoonshotAI/Moonlight/pull/5) mergedAt=2025-02-24T05:26:10Z，两棵树 PDF 用 PDFKit 取 §2.3/3.3 后定点对照，重要修订见报告。后续 README 图标、引用与 Megatron-LM 链接不单独准入。 |
| SRC-TENCENT-HUNYUAN | 授权暂停；未发请求、不补镜像、不引用结果。不将暂停等同于该历史来源不存在。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首屏最早 GLM-ASR-Nano 2025-12-09，[发布说明](https://docs.z.ai/release-notes/new-released) 及官方域的 GLM/多模态/Agent + 2025-02-24 定点查也未获得当期目录。缺口隔离。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 与 [Public Papers](https://seed.bytedance.com/en/public_papers)；官方 API header x-tt-locale: US，按 publish_year=2025、count=20、order_desc=true：[论文 type 1 p60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true) 15 条，尾 ID219 PublishDate=1740412800000（北京 02-25）、next=80；[p80](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=80&order_desc=true) 13 条，首 ID202=1739721600000（02-17），has_more=false。[技术 Blog type 2 p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=20&order_desc=true) 18 条，在 ID2455=1740412800000 与 ID2439=1739289600000（02-25 与 02-12）处跨窗停止，不读下页。SDD 合作者姓名和机构由 exact v1 核，对 Seed 目录不补造记录。 |
| SRC-BAIDU-ERNIE | [旧 Blog](https://ernie.baidu.com/blog/zh/) → [现行 Research](https://ernie.baidu.com/zh/research/) 按日期和文心机制定点，最早可见开放 ERNIE 4.5 资料为 06-30；[Q1 厂商披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results) 将 4.5/X1 上线定位 03 月，非 02-24，不能代替该日技术切片。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/) 及 [早期 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo) 的 metadata createdAt=2025-04-26T09:31:17.000Z；是该来源晚起的旁证，并非把 Git 实体日期当首篇论文日期。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 定点找模型、生成/后训练/系统。原件 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 2025.1.15、[Image-01](https://www.minimax.io/news/image-01) 2025.02.28 跨窗，不能填同期目录。 |
| SRC-OPENREVIEW | 只按 NIB/Probe Pruning 的 ICLR 接受/更早正文线索核，不扫全会或指定暂停项。论坛/notes 查询 challenge，保留可确证的 NIB 出版信息与 Probe 日期缺口。不触发其他会议、协议、评测套件或源码扫描。 |

## 代表性筛选与版本判据

| 身份 | 判断与必要依据 |
| --- | --- |
| Claude Code limited preview | 与 Claude 3.7 同一个原始发布入口。CLI 能读/编辑/执行不证明独有运行时或收益；公告的模型基准与产品真实 runner 不混作一项新机制。 |
| OpenAI Deep research System Card；Qwen QwQ-Max-Preview | 两项官源日期见上节。按北京时间均为 02-25，交 02-26 日报核，不写入本窗候选。 |
| 2502.14868；2502.14897；2502.15155 | 法规框架的解释义务讨论、金融情绪任务和特定语料言论分类分别是政策/领域应用，不提供新模型训练、推理或平台机制。 |
| 2502.14905 | 题摘给 GRPO + 合成结构数据和 SFT；只提升受测遵循率，未将现有硬结构约束的保证、行为或成本边界改写。与 2502.14969 的同一 grammar 内输出 token 设计反证区分。 |
| 2502.14910；2502.15381；2502.15336 | 第一项聚类挑校准样本再做进化剪枝，是受测模型的局部启发式，题摘不足证明独立设计边界；第二项定领域视觉 encoder 组合，摘要不支持交互/泛化机制新约束；第三项领域图谱综述，不单独提供可核反证。 |
| 2502.14914；2502.15563 | 可读完整题摘。主要新增评价维度/任务数量和领域切片；不把构造更多题目直接换算为系统选型中的独立因果结论。 |
| 2502.14912；2502.15013；2502.15224；2502.14944 | 材料、科学领域与生物设计应用等暂停研究；按标题/范围停止，不恢复正文或实验。 |
| 2502.15334；2410.17141；2502.09673v2 | 前两项的新增目标是规避或攻击能力，没有可隔离防御机制，不复现、不保留方法。后者 v1 已有两类长推理训练数据，v2 新增 70B 不同成品模型的比较，不是匹配训练消融；不以其攻击人口衍生新防御证据，保留“对齐另验”的原边界即可。 |
| 2502.15451 | §3–4/Table 1 以整数规划重算 MoE bias 方向，合成路由 score 的均衡不代表真实模型质量、GPU 联合通信或实际训练步；明确缺少足以改变原 Loss-Free Balancing 选择的现实约束对照。未因关键词入选。 |
| 2502.15280 | 在线 actor/critic 的球面约束有独立 RL 价值，但随机环境/视觉连续控制训练结果不直接支撑本窗的 LLM preference objective 或 VLA 机制；不拿算法名扩池。 |
| 2502.14907 GneissWeb | [IBM 首发](https://research.ibm.com/blog/gneissweb-for-granite-training) 显示 21 Feb 并以 datePublished/time = 2025-02-21T20:00:00.000Z 定时（北京时间 02-22）；[作者正文提交](https://huggingface.co/datasets/ibm-granite/GneissWeb/commit/afbe9e505677f89325b87263b2bcdca4513fc88c) 为 2025-02-21T19:18:36.000Z，同为北京 02-22。官方原文已给分片 exact substring 去重、类别敏感的组合筛选、主要对照和局限；后续 arXiv v1 无需重复收同核心。在 02-23 的真实归属日报去重或定点复原，不宣称论文二进制完全相同。 |
| 2502.14902 PathRAG；2502.15349 AttentionEngine；2502.15672 VaViM/VaVAM；2502.15043 DDAT | [PathRAG 早树](https://github.com/BUPT-GAMMA/PathRAG/tree/b3964c0963375cd70a8dcc6f532135fb2f74d3ed) 02-18 只证作者工件日期，外部 issue #1 02-26，不据此倒推首篇正文。[AttentionEngine 02-11 merge](https://github.com/microsoft/AttentionEngine/commit/0c45b5000ea5aca3ca6b088d1658cff873892dba) 与 [VaViM 02-20 README](https://github.com/valeoai/VideoActionModel/blob/ccd6fda8e0a70dbdb8e8ab5c50b5ef320ec19b1a/README.md) 已有实现/架构线索，作者报告只采用新增比较而非首套实现。DDAT 的更早提交不证明 README/正文已对外；定点核 [项目页](https://iconlab.negarmehr.com/DDAT/) 及 [作者工件史](https://github.com/labicon/DDAT/commits/main/) 的页与仓版本，不能拿 02-24 美国西岸下午的更新作更早北京 02-24 公开证据。 |
| 2502.14889 NIB；2502.15618 Probe Pruning | [NIB 的 ICLR 正式条目](https://proceedings.iclr.cc/paper_files/paper/2025/hash/392d0d05e2f514063e6ce6f8b370834c-Abstract-Conference.html) 与 [OpenReview 作者索引](https://openreview.net/search?content=authors&group=all&sort=cdate%3Adesc&source=forum&term=~Fang_Chen3) 指同项 Published 22 Jan 2025、Readers Everyone，与 arXiv New 同核心，不重收。Probe 的 [ICLR 正式原件](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b44efaa3b7a389ea56c7ee9d6589e800-Abstract-Conference.html) 和[作者 02-12 北京早树 README](https://github.com/Qi-Le1/Probe_Pruning/blob/0e31a1a1e09bacd6c399b8773992ce732e0b2daa/README.md) 都有同核心方法；OpenReview 直接时间元数据请求为 challenge/HTTP 403。早树日期不是公开凭证，按日报 §5 隔离，不以题摘或接受日期猜首公开日。 |
| 2410.11701 Magnifier Prompt | [官方 abs](https://arxiv.org/abs/2410.11701) 标 v2 (withdrawn)，备注方法对更新 MLLMs 不工作，不保留撤回版本为候选、证据或 Books。 |
| 2407.17866 Financial Statement Analysis | 当批 Replacement 明示作者在复算发现数据/分析不一致后撤下，且属财报任务。本窗只记撤下与范围，不以旧结果作知识支持。 |
| 2502.09933；2502.11517；2501.12835；2502.14282；2502.14377；2502.14420；2502.13417 | MIR-Bench 的 v2 是链接；Pasta v2 与 v1 直接对照只有局部文字，未改关键速度/质量表；AdaRAGUE v2 变动为代码/数据入口。PC-Agent、RelaCtrl、ChatVLA 与 RLTHF 对照机制、相关结果表后未发现当窗版本改变既有主张，不作第二次首发。 |

[Wayback 可用性查询](https://archive.org/wayback/available?url=https%3A%2F%2Fwww.zhipuai.cn%2Fzh%2Fresearch&timestamp=20250224140000) 同参数定点核 Z.ai/ERNIE/MiniMax：最近分别是 20260628180638、20250630092452、20260601015052，不能还原本窗目录。实际取回的 Anthropic、Meta 和 Google 原件 HTTP 200 返回 gzip，解压后才评估页面，未把 200 或存档定位当正文覆盖。

先取两项机构正例与三类典型排除作独立准入校准，再对 New 和 Replacement 分批复核；重点区分实际研究增量、公开版本与脚手架/运行配置。日报 §3–4 是完整的最终采用清单；本文件不再维护平行的评分/Books 表。
