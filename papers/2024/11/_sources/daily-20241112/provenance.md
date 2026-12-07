# 2024-11-12 Daily：来源检查与日期证据

- 报告日 2024-11-12；窗口 `2024-11-11`（Asia/Shanghai）。检查开始于 2026-12-02 18:30 +08:00。未读取旧周报、临近日报或 Catchup。
- 只扫描每日入口及定点触发的 OpenReview。腾讯混元及不可拆分材料、指定 Google/OpenReview 项不打开原始、镜像或派生入口；AI for Science 暂缓。

## arXiv 原榜

[Wayback 原样 replay](https://web.archive.org/web/20241111023832id_/https://arxiv.org/list/cs/new)；原 URL 为 `https://arxiv.org/list/cs/new`。2026-12-02 18:30 +08:00 下载 HTTP 200；响应 `Content-Length=1929107`、`X-Archive-Orig-Content-Length=1929107`，字节实收 1,929,107，正文末 `</body></html>` 完整；SHA-256 `bfdeff90c2150e215d0b3978293d779fe5bc28fdd656ca3d0abd6dbd158b93d4`。日期行明确列 Monday, 11 November 2024，Memento 与原 HTTP 日期均为 02:38:32 GMT，即北京时间 10:38:32；捕获时刻不是各篇精确公告时刻。实际按 `dt/a[name=item…]` 及 abstract ID 验出 New 377（1–377）、Cross 39（378–416）、Replacements 251（417–667），合计 667 个唯一 ID；停止于 item 667，无下一页。

宽榜检索仅用于在固定公告中定位主题：cs.CL/LG/DC/AI 上查大语言模型、优化/蒸馏、分词/训练配比、推理、parallelism、speculative、多项生成、长窗口和状态；cs.CV/RO 查多模态生成、world model、VLA、导航；cs.AR/PL/OS/PF 查 GPU/内核、量化、迁页、推理并行/流水；cs.IR/MA 查 RAG、检索、Agent/工具调用与 workflow。对标题以例如 `language model|foundation|multimodal|world model|GPU|attention|pipeline|quantization|distill|speculative` 找主路由，加 `prefix|inference|cache|low.rank|mixed.precision|offload|kernel|zero.shot|instruction.tun|retriev|language.ground|embodied|sampling|alignment` 同义补检。New/Cross/Replacement 分开判断；对可能相关读取榜中完整题摘，去掉同 ID 的不同主题命中，再定点读必要说明。明确范围外、无安全/纠错信号的标题示例不读完整原文。没有把 667 个原榜索引逐篇送审。

以原榜当日公告证明 arXiv 公开事件；当前 [arXiv history](https://info.arxiv.org/help/availability.html) 只作定点版本、日期和撤回检查。提交时刻不是公开时刻。例如 Scattered Forest Search v1 提交为 2024-10-22 01:58:29 UTC，而原榜 new item 1；FineTuneBench v1 是本日 new item 33，v2 提交 2024-11-11 21:48:52 UTC 已落北京时间次日（并非本日公告版）。未用 DataCite created 倒推时间。

## OpenReview 主题触发

用 [OpenReview 标题 API](https://api2.openreview.net/notes/search?content=title&term=Recycled%20Attention&limit=5) 以项目名/完整标题找相近公开正文；逐项核对论坛 note 的精确标题、作者/贡献特征及 `readers=["everyone"]`、`odate`、`pdate`、`cdate` 和 PDF 字段，不把 Jan 1 占位或 metadata 索引条目记为真实正文公开。只处理标题命中的具体线索，不浏览 venue 投稿全量。精确文件与处置见[候选筛选](screening.md)。

## 每日入口停止点

| ID | 当日入口与停止点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 页面 HTTP 200；[官方 news RSS](https://openai.com/news/rss.xml) 查 Nov 2024 日期、有边界的研究/模型条目；原 feed 当月可见条目由 11-13（客户故事）往上至 11-21；11-11 未见主线发布。不把 RSS 没记录当历史全站证明。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news) 可读；按 11-10–11-12 和模型/agent/eval 搜索，定点反核 [Evaluation](https://www.anthropic.com/research/statistical-approach-to-model-evals) 是 11-19；[system cards](https://www.anthropic.com/system-cards) 中目标 2024 邻近是 10 月。未找到带日的完整历史 Research 分页。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/publications/) 和 [Research pubs](https://research.google/pubs/) 可读当前目录；日期定点另到 [Google Research Blog](https://research.google/blog/) 的 11-11 原文。核 [GenSelfie](https://research.google/blog/generating-zero-shot-personalized-portraits/)；洪水预测领域应用不进入。本日指定材料严格隔离。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 为现行索引、[publications](https://ai.meta.com/research/publications/) 仅返回 45 字节非历史清单。定点打开 [HOI-Swap](https://ai.meta.com/research/publications/hoi-swap-swapping-objects-in-videos-with-hand-object-interaction-awareness/) 11-11 目录页，与 [arXiv 作者稿](https://arxiv.org/abs/2406.07754) 与 [NeurIPS 原页](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8d17fe1feff1a6a619b1e3229eb94712-Abstract-Conference.html) 对过同一两阶段方法，6 月已有正文。不以目录上架当 11 月新增机制。 |
| SRC-QWEN | [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 的 2024-11 项，最早可见为 [Qwen2.5-Coder 全系列](https://qwenlm.github.io/blog/qwen2.5-coder-family/) 11-12 00:00:02 +08:00（原标 11-12，窗外）；亦有 Turbo 11-15、QwQ 11-28。未见 11-11；未抓每周入口。 |
| SRC-DEEPSEEK | [DeepSeek 官方](https://www.deepseek.com/) 可读。11-11 窄查模型/训练/推理相关官方文章，最近具名 [R1-Lite Preview](https://www.deepseek.com/en/news/r1-lite-preview/) 为 11-20。当前首页不保 2024 完整研究清单。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 可达，[更新史](https://platform.kimi.com/blog/posts/changelog) 的 2024-11-04 和 12-02 之间无当日条目，官方组织网页 [repositories](https://github.com/orgs/MoonshotAI/repositories?type=all) 可达（API 403），及官方 [Mooncake 时间线](https://github.com/kvcache-ai/Mooncake/blob/main/README.md) 复核；早于窗的技术报告/trace 和 11-28 Transfer Engine 不移本窗，历史 blog 非全目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不扫描任一入口，不复用合署材料或镜像。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 与 [release notes](https://docs.z.ai/release-notes/new-released) HTTP 200，从 2024-11-11 日期定位 GLM/Agent/推理，再触达 [官方研究组索引](https://github.com/THUDM) 等已知项目窄线索；未恢复日期连续的 2024 Research 出版目录。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) HTTP 200；[2024 过滤降序 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，`x-tt-locale: US`。论文类型 1：游标 0 实收 19 项（北京时间日期 12-19 至 10-03、含 article 132），游标 20 实收 18 项（10-02 至 05-02）。继续游标 40 只会更早，不打开；不把 `total=52` 作实收。Blog 类型 2：游标 0/20 实收 2/0 项（前页 12-12 至 10-11），20 的 `has_more=false`。在窗为 SeedEdit，LSH-MoE article 157 的 `PublishDate=2024-11-12T16:00Z` 实为北京时间 11-13，不归本窗。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 返回现版首页；查 [研究目录](https://ernie.baidu.com/zh/research/) 并联合[官方千帆大模型产品更新史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 的 `h2 id="2024年11月"` 到下一 `h2 id="2024年10月"` 的独立切片。响应尾部分未取全，但此月边界都在。月切片的完整 15 个有日的公示行包括 11-7、11-12，不含 11-11。2025 年同名日期不混入。 |
| SRC-XIAOMI-MIMO | [MiMo Paper/Blog](https://mimo.xiaomi.com/) 与 [团队](https://github.com/XiaomiMiMo) 的首发依据，MiMo 原始模型线晚于本窗；不拿其它小米研究代替 MiMo 家族。 |
| SRC-MINIMAX | [EN Blog](https://www.minimax.io/blog)、[中 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 可响应，11-11 定点窄查；[旧 abab/MoE 发布](https://www.minimax.io/news/3-billion-interactions) 为 2024-08-31，[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 晚于本窗；未恢复连续完整的 2024 技术 blog 目录。 |
