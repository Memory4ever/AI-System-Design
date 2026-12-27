# 2023-07-24 Daily discovery

作者：Wegener。只处理目标日报日前一个完整北京时间自然日：2023-07-23 00:00 至 2023-07-24 00:00（左闭右开），即 UTC `[2023-07-22 16:00, 2023-07-23 16:00)`；美东夏令时周六 12:00 至周日 12:00。没有使用 Catchup、打开暂停来源、改动共享文件或归属其他日报的候选。

## 同期公告和补检

- [同窗 CDX 原始索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230722160000&to=20230723155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)：精确 `arxiv.org/list/cs/new` 的 HTTP 200 索引 105 条。归组：`OME5IMDFN5LVYAA6WQT2DGGOA7RFKGGS` 23 条、`BBQNYXZHUOGG2JEMIOKC2A4QUUYWMEHF` 63 条、`BA2XXPRANUI53LQRXNHOQFX7HV3GX66J` 19 条。每组实际打开一份；不同存档响应摘要不等于不同公告。
- 计数：按榜单栏目解析，只取 `<dt>` 中 `title="Abstract"` 的主 `/abs/` ID，按 ID 去重，不计说明文字、次级链接或同一 ID 的附件。指纹按原顺序、LF 连接 ID、末尾无 LF，取 SHA-256。旧榜 `fde2541f7ce22f47bbeb6b7c991f38cc98f9c84c7dcf1d96daf2e9ddbcda9161`；新榜 `82022e77813f9b91b842a23104334f6ca16757c100e6fb551f6fd1faad0c1cb3`。

| 位置（UTC 存档捕获时间） | 实取公告 | New / Cross / Replace | 证据 |
| --- | --- | --- | --- |
| 窗前 07-22 15:58:22 | Fri, 21 Jul | 396 / 55 / 227 = 678 | [原榜](https://web.archive.org/web/20230722155822if_/https://arxiv.org/list/cs/new) |
| 窗内 07-22 16:04:12、07-23 04:17:39、15:38:50 | Fri, 21 Jul | 各 396 / 55 / 227 = 678，全部旧榜指纹 | [首](https://web.archive.org/web/20230722160412if_/https://arxiv.org/list/cs/new) · [中](https://web.archive.org/web/20230723041739if_/https://arxiv.org/list/cs/new) · [末](https://web.archive.org/web/20230723153850if_/https://arxiv.org/list/cs/new) |
| 窗后 07-23 16:17:23、07-24 00:17:41、00:32:33 | Fri, 21 Jul | 各 396 / 55 / 227 = 678 | [窗后](https://web.archive.org/web/20230723161723if_/https://arxiv.org/list/cs/new) · [00:17](https://web.archive.org/web/20230724001741/https://arxiv.org/list/cs/new) · [00:32](https://web.archive.org/web/20230724003233/https://arxiv.org/list/cs/new) |
| 窗后 07-24 00:48:11、08:02:25 | Mon, 24 Jul | 各 227 / 38 / 168 = 433，新榜指纹相同 | [00:48](https://web.archive.org/web/20230724004811/https://arxiv.org/list/cs/new) · [08:02](https://web.archive.org/web/20230724080225/https://arxiv.org/list/cs/new) |

[arXiv 正常公告时刻](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)中的周日 20:00 EDT 对应 07-24 00:00 UTC、北京时间 07-24 08:00。此为名义批时，非存档捕获时刻；实际回放捕获对照如上，不推断对全站生效的精确时刻。07-24 公告标题、回放时刻、单篇提交版本日期分别使用，不相互代替。

[DataCite 同窗补检原始 JSON](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-22T16%3A00%3A00.000Z+TO+2023-07-23T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)：`data=[]`、`meta.total=0`、`meta.totalPages=0`，无下一页。使用 `registered`，不是 `created`、`updated` 或作者提交日期；补充指定发行方的初始登记可见性，不拿它证明修订空或其他源全覆盖。三类没有当窗榜单事件可供继续分层，不把 678 或 433 个窗外条目变成本窗主题池。

## 具名排除

**Google Research。** 实取[七月月档](https://research.google/blog/2023/07/)及 [`?page=2`](https://research.google/blog/2023/07/?page=2)同 9 个文章路径、同序、无实际下一页。唯一 07-23 卡是[《Google at ICML 2023》正文](https://research.google/blog/google-at-icml-2023/)；官方页面仅给 `July 23, 2023`，未给可靠时分/时区。读正文的会议活动说明、展示与论文链接：介绍接下来一周的报告、教程、工作坊及参会论文，不发表某一新技术对照或实测。只沿训练、推理、表示及多模态相关入口定点核，不把整份参会名录当作候选列表。各版本日期下列用 arXiv 自身的 UTC 历史，判断只使用其明确早于窗口这一事实。

| 直接相关原件 | 日级判断 |
| --- | --- |
| [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192) | v1 2022-11-30，v2 2023-05-18；导读不是新的解码算法发布。 |
| [Scaling Vision Transformers to 22 Billion Parameters](https://arxiv.org/abs/2302.05442) | v1 2023-02-10；不是本窗模型首次公开。 |
| [Arithmetic Sampling: Parallel Diverse Decoding for Large Language Models](https://arxiv.org/abs/2210.15458) | v1 2022-10-18、v2 2023-06-01；是旧解码稿。 |
| [Transformers learn in-context by gradient descent](https://arxiv.org/abs/2212.07677) | v1 2022-12-15、v2 2023-05-31；用此作者历史排除，不把会议排程作为修订。 |
| [Pix2Struct](https://arxiv.org/abs/2210.03347) | v1 2022-10-07、v2 2023-06-15；不是本窗训练机制首次公开。 |
| [Efficient Training of Language Models using Few-Shot Learning](https://proceedings.mlr.press/v202/j-reddi23a.html) | 精读 [PMLR 版](https://proceedings.mlr.press/v202/j-reddi23a/j-reddi23a.pdf) §3.2 及 §4.3：相关机制是从训练过的较浅 few-shot 模型逐阶段堆叠并继续训练，不是导读本身的贡献。[卷页](https://proceedings.mlr.press/v202/)明列 07-03 出版、Honolulu 07-23 至 07-29 开会；该篇原 HTML `citation_publication_date=2023/07/03`，卷页列同一精确论文与页码 14553–14568。站内旧稿证据足以排除本窗首次公开；不从会议范围、OpenReview 访问失败或后来的页面抓取日反推版本时钟。未见导读指向本窗有技术增量的修订。 |

**DeepMind。** [官方 ICML 导读](https://deepmind.google/blog/google-deepmind-research-at-icml-2023/)与 `article:published_time=2023-07-20T00:00:00+00:00` 一致，归窗外。本窗 [deepmind.com 旧 Blog](https://web.archive.org/web/20230723011813/https://www.deepmind.com/blog)确取主页面；可见主卡为 `Using AI to fight climate change`、卡片标 07-21，属于应用导读，不沿此旁支。该页可见选编不是完整日期序列；独立 Research/旧 Publications 未取到同窗条目页，仍缺。Google `/pubs/` 及 `research.google.com/pubs/` 精确 CDX 同窗为空；官方 Google 导读当前页可读，旧 `ai.googleblog.com/2023/07/google-at-icml-2023.html` 同窗查询重试超时，不声称旧入口为空或历史后台状态。

**FAIR。** [03:46:41Z](https://web.archive.org/web/20230723034641id_/https://research.facebook.com/) 与 [04:22:46Z](https://web.archive.org/web/20230723042246id_/https://research.facebook.com/) 两份根页实取 200，旧 Research Publications 区六个卡片同序：姿态引导生成、多角色交互动画、Animated Drawings、带检索的数学推理、硬盘故障预测、点云 Straight Flows。卡片 slug 原顺序按 LF 连接、无尾 LF 的 SHA-256 为 `dc4640177ea370809124865f2e594fecb522adb28af2f342063ade6efb532c54`。第一张[作者项目](https://poseguided-diffusion.github.io/)绑定 [2303.17598](https://arxiv.org/abs/2303.17598)，v1 03-30 UTC，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2303.17598)登记 03-31 01:09:16 UTC。策展卡抓取日期不是论文日期；其余卡不因抓取日生成候选。独立 `research.facebook.com/publications`、`ai.facebook.com/research` 精确 CDX 空；`ai.meta.com/research` 查询超时。此判断只覆盖两份实际可读选编。

**OpenAI / Anthropic。** [OpenAI RSS](https://openai.com/news/rss.xml)对 1,481 个日期字段按时区解析，最近窗前后项为 07-21 07:00 UTC 的 [Moving AI governance forward](https://openai.com/index/moving-ai-governance-forward/)与 07-26 07:00 UTC 的 [Frontier Model Forum](https://openai.com/index/frontier-model-forum/)；前者是治理承诺，非技术审阅材料。精确 Research 路径带与不带尾斜杠 CDX 均空。Anthropic `/research`、`/news` 两路径同窗精确 CDX 空；[2024-01-17 捕获的旧 News 原页](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)内嵌 `publishedOn` 重解析，7 月列出的日期为 11、18（两条）、25、26，本窗无命中。新发起的回放超时，日期来自此前已保存的这份原始响应，不拿旧 News 补成独立 Research 的同窗全集。

## 其他来源的实际停止范围

机构历史 CDX 用同一 UTC 输入上下界、精确 URL、状态码 200，不作域名通配；空索引只指该 URL 无捕获。GitHub API 初查 HTTP 403，改用 GitHub 官方 HTML 提交筛：`https://github.com/{org}/{repo}/commits/{branch}/?since=2023-07-22T16%3A00%3A00Z&until=2023-07-23T15%3A59%3A59Z`（[实查示例](https://github.com/QwenLM/Qwen/commits/main/?since=2023-07-22T16%3A00%3A00Z&until=2023-07-23T15%3A59%3A59Z)）。以下八仓均回 HTTP 200，内嵌 `.payload.commitsRefRoute` 记录请求范围、`commitGroups=[]`。只作为明定分支的公开补查，不代理模型始发、技术博客、其他分支和标签；有具名线索后再精确核查。

| 来源 | 实取结果与停止点 |
| --- | --- |
| Qwen | `qwenlm.github.io/` 本窗精确 CDX 空；GitHub `QwenLM/Qwen:main`、`QwenLM/Qwen-VL:main` 日期筛空。 |
| DeepSeek | `www.deepseek.com/` 本窗精确 CDX 空；`deepseek-ai/DeepSeek-Coder:main` 日期筛空。 |
| Moonshot | `platform.kimi.com/blog` 本窗精确 CDX 空；`MoonshotAI/.github:main` 与 `MoonshotAI/moonshotai.github.io:master` 日期筛空。组织 REST 未获 200，不宣称枚举其所有仓。 |
| Tencent Hunyuan | 暂停，不查入口与后备。 |
| Z.ai | `www.zhipuai.cn/zh/research` 精确 CDX 重试超时，非空索引；`zai-org/ChatGLM-6B:main` 日期筛空。 |
| Seed | `seed.bytedance.com/en/research` 精确 CDX 空；`/en/public_papers` CDX 重试超时。当前官方 [Public Papers](https://seed.bytedance.com/en/public_papers) 英文 2023 API 以 0→10 游标实读 10+1 个记录，第二页 `has_more=false`；按目录日期最近 06-13、08-28，不能代替同期博客。 |
| Baidu ERNIE | `ernie.baidu.com/blog/zh/` 精确 CDX 重试 TLS 错误；`PaddlePaddle/ERNIE:main` 日期筛空。 |
| Xiaomi MiMo | [发行人季报第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)把首个开源 MiMo 推理模型定在 2025-04；仅这一模型线不适用，不推及机构其他历史发布。 |
| MiniMax | `www.minimax.io/blog`、`www.minimaxi.com/blog`、`agent.minimax.io/docs/techblog` 的 CDX 重试均 TLS 错误；`MiniMax-AI/MiniMax-01:main` 日期筛空。 |

## 独立复核交接

1. 重算 CDX 三组代表的 `<dt>` 主 ID、旧榜指纹与实际前后公告；对着 UTC/BJT 校验 07-24 00:17、00:32 仍回放旧榜，00:48 实取新榜，核 DataCite 查询的字段、闭开边界和停止点。
2. 定点打开 Google 导读、Reddi 等 PMLR 单篇与卷页，抽核任一作者版本史；打开 DeepMind 实取原件及 FAIR 两份选编并核 Pose-guided 原件。区分机构标日、会议日期、出版社出版日期与 Wayback 捕获日。其余 14 行按实际范围与技术主题抽核，不回扫相关会议与窗外公告。
3. 若这些判断通过，可独立签收本窗 0 个确认候选、无 Books 改动、所列机构外部缺口隔离；否则指出确切需修点。作者不签 §6，也不预填独立回执。
