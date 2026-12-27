# 2023-07-30 Daily：原榜、具名判断与交接

作者：Wegener。窗口北京时间 07-29 00:00 至 07-30 00:00（左闭右开），UTC `[2023-07-28 16:00, 2023-07-29 16:00)`，即美东夏令时周五 12:00 至周六 12:00。无 Catchup、无暂停来源恢复、不创建其它日期/频率的报告。

## 同期公告和补检

[精确 `cs/new` 同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230728160000&to=20230729155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)：86 个有效捕获索引，分为 `F25B2LMDH3GKPXZ2BIW7TSNY7B3BCKTI` 27、`ZYRVQIAJRSNOQXKNSRSSJWX5ALUFOYEY` 42、`4YW3GF6OXARSDSBYAH7ZQCC5IIX5HUKR` 17。每组实际读一份并核窗尾。仅取各 `<dt>` 内 `title="Abstract"` 的主 `/abs/` ID，按身份去重；原序 ID 用 LF 连接且无尾 LF。07-28 榜的 SHA-256 为 `225713d2ce28695bd66aa920303952db0290bcb6df20854c84e62946b55efe92`，07-31 榜为 `99d48edff2c5f1e6e14b6e704f9f05e3f1f19a539981516b6b43a956ba86dfc8`。右侧列的原件均实际收到 HTTP 200 并核 `Memento-Datetime`，不是只看 CDX。

| 捕获时刻，UTC | 公告标题日 | New / Cross / Replace | 回放原件 |
| --- | --- | --- | --- |
| 窗前 07-28 14:48:07 | Fri, 28 Jul | 273 / 48 / 169 = 490 | [窗前](https://web.archive.org/web/20230728144807/https://arxiv.org/list/cs/new) |
| 窗内 07-28 16:09:56、07-29 00:20:07、02:27:28、15:28:11 | Fri, 28 Jul | 各 273 / 48 / 169 = 490 | [窗首](https://web.archive.org/web/20230728160956/https://arxiv.org/list/cs/new) · [第二摘要](https://web.archive.org/web/20230729002007/https://arxiv.org/list/cs/new) · [第三摘要](https://web.archive.org/web/20230729022728/https://arxiv.org/list/cs/new) · [末](https://web.archive.org/web/20230729152811/https://arxiv.org/list/cs/new) |
| 窗后 07-29 16:16:04、07-31 00:02:30、00:33:16 | Fri, 28 Jul | 各 273 / 48 / 169 = 490 | [近窗后](https://web.archive.org/web/20230729161604/https://arxiv.org/list/cs/new) · [00:02](https://web.archive.org/web/20230731000230/https://arxiv.org/list/cs/new) · [00:33](https://web.archive.org/web/20230731003316/https://arxiv.org/list/cs/new) |
| 窗后 07-31 00:48:29 | Mon, 31 Jul | 224 / 34 / 152 = 410 | [已换榜](https://web.archive.org/web/20230731004829/https://arxiv.org/list/cs/new) |

[官方历史规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的 EDT 周五、周六不排常规公告；周日 20:00 EDT 的下一批名义时刻为北京时间 07-31 08:00。08:33 仍抓到旧榜，08:48 已抓到新榜；不推全站切换时刻。旧榜标题日也不按当前捕获时间改写。实际约束无本窗 New/Cross/Replace 批可按语言、视觉/VLA、训练、推理、检索/Agent 主题切出候选池，旧/新批均不逐项重扫。[DataCite 同窗检索](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-28T16%3A00%3A00.000Z+TO+2023-07-29T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)：`registered`、`arxiv.content`、`data=[]`、`meta.total=0`、`totalPages=0`，无下一页；不独立证明修订空，不涵盖其它发行方。

## 机构证据和具名判断

- **OpenAI / Anthropic。** 实取 [OpenAI 同窗 07-29 13:06:30Z 原 Research](https://web.archive.org/web/20230729130630/https://openai.com/research)的 20 个选编链接，顶部 Frontier AI Regulation 是早前文章；正反两种斜杠 CDX 均指同一捕获。官方 RSS 日期筛 1,481 条，没有窗内条目；最近是 07-26 07:00Z Frontier Model Forum、08-01 07:00Z workshop proceedings。Anthropic 同窗 `/research`、`/news` 的精确 CDX 空；[旧 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)实际重取、重筛 `publishedOn`，07-26 至 08-08 之间无条目。只采用这些实际切片，不封闭独立 Research 缺口。
- **Google / DeepMind 与 RT-2。** [Google Research 7 月档](https://research.google/blog/2023/07/)与 [`page=2`](https://research.google/blog/2023/07/?page=2)九个正式链接同序，最晚 07-26；[DeepMind 第 11 页](https://deepmind.google/blog/page/11/)读到本次相关的 RT-2 卡。单独实取 [DeepMind 原始文章](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)的 `article:published_time=2023-07-28T00:00:00+00:00` 与[作者在 Google 官方的主文](https://blog.google/innovation-and-ai/products/google-deepmind-rt2-robotics-vla-model/)的 `datePublished=2023-07-28T09:00:00+00:00`，两字段均早于窗首；另读其[项目正文和原始 PDF](https://robotics-transformer2.github.io/assets/rt2.pdf)，封面 `28 July 2023`，不自行补时。相关机制是预训练 VLM 复用 token 生成、混合网页任务和机器人演示继续训练，作者给定场景下验证语义迁移；不是会议导读、仓库刷新或本窗新增报告。单篇 [arXiv v1](https://arxiv.org/abs/2307.15818v1)只有一次提交（07-28 21:18:02Z，晚于美东周五 14:00 cutoff），名义最早为美东周一 20:00，即 08-01 00:00Z，[同一 DOI `findable` 注册](https://api.datacite.org/dois/10.48550/arXiv.2307.15818)为 08-01 01:43:26Z（`arxiv.content`）。依合同两界同属北京 08-01，只限定 arXiv 公告日，不覆盖早发的机构正文或替精确生效时刻。Google `/pubs/`、`research.google.com/pubs/` 及 DeepMind 现 Research/旧 Publications 各精确同窗 CDX 显示无捕获；未将月份、会议结束日或域外研究转置进本窗。
- **Meta FAIR。** [23:15:52Z](https://web.archive.org/web/20230728231552/https://research.facebook.com/)、[03:01:02Z](https://web.archive.org/web/20230729030102/https://research.facebook.com/)及[07:32:24Z](https://web.archive.org/web/20230729073224/https://research.facebook.com/)三份实际原页显示六张同序研究卡：多人动画、Animated Drawings、检索、硬盘预测、Straight Flows、姿态引导合成。slug 有序 LF 无末尾 LF 指纹 `d683b96db535e86db48a472503992fc35f96fe10818cbbf22c32b5126d1855e4`。最先出现的多角色动画回绑[作者稿 2305.20041](https://arxiv.org/abs/2305.20041)，[同一 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.20041)已于 06-01 01:18:53Z 登记。定点补查的[表示学习卡](https://ai.meta.com/research/publications/learning-useful-representations-for-shifting-tasks-and-distributions/)标 07-27，匹配[作者 arXiv](https://arxiv.org/abs/2212.07346) 2022-12 v1、2023-01 v2，下一版提交 07-31；[同一 PMLR 论文](https://proceedings.mlr.press/v202/zhang23b.html)的会议区间不作为新机制发布日期。同期独立 `research.facebook.com/publications` 与 `ai.facebook.com/research`、`ai.meta.com/research/` 精确 CDX 空，不能从三份精选推出零机构发布。
- **Together 32K：区分待定发布与已核卡片。** 读[作者原文](https://www.together.ai/blog/llama-2-7b-32k)的“Extending LLaMA-2 to 32K context”和紧接的 PG-19/HELM 对照。相关点不是首创 Position Interpolation，而是 4K 基座加插值、长文继续预训练和示例打包的 32K 制品，附 32K 长文困惑度与同短窗的 HELM 对照；表中 32K 无配对基座，短窗评估或 PPL 不能证明任意长距离利用；训练配比与位置方案一并变化，未单独归因，也没有采用速度宣传。最接近的 Books owner `MODEL-LONG-CONTEXT` [Ch22「Effective utilization 为什么不能由长度推出」](../../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)已经把验证 loss/困惑度和远位检索拆开，要求绑定域、长度、位置和预算。此线索无本窗可采命题、不写 Books。
- Together 的 `datePublished` 仅 `2023-07-28`，不填时区或时分。[作者仓提交时间线](https://huggingface.co/api/models/togethercomputer/LLaMA-2-7B-32K/commits/main)最早 07-26；这些是仓/提交记录，不证何时公开。[同仓第 1 条讨论的 HF API](https://huggingface.co/api/models/togethercomputer/LLaMA-2-7B-32K/discussions/1)的 `createdAt=2023-07-29T02:24:53Z` 只给仓已公开可见的最晚界，不能排除窗前可见。现域/旧 `together.xyz` 与精确 HF 模型 URL 的同期存档索引多次 TLS 失败，不作空档证据。定点比对[窗前树 `5852170`](https://huggingface.co/api/models/togethercomputer/LLaMA-2-7B-32K/tree/585217057d4aad1bafabb8b85d2d4e7b8eda29c3?recursive=false)与[窗口内提交树 `dee7ede`](https://huggingface.co/api/models/togethercomputer/LLaMA-2-7B-32K/tree/dee7ede56b6e7ea37d3120c047f02f4749cf83e5?recursive=false)：12 路径中只有 README OID 变；配置、两权重分片、tokenizer 与模型代码 OID 没变。前后 raw 卡片只有 `license: apache-2.0` → `license: llama2`，在后版记录为 07-28 22:40:53Z 的提交。是卡片标识差异，不是新技术或法律结论；作者发布事件的技术价值与日期缺口仍保留，不以卡片提交作首发，亦不拿讨论贴作性能证据。

## 其他来源的实际停止范围

机构历史档以精确 URL 和同一 UTC 日期范围筛 HTTP 200，只在可读资料内作结论。GitHub 采用官方网页 `.../commits/{branch}/?since=2023-07-28T16%3A00%3A00Z&until=2023-07-29T15%3A59%3A59Z`（[实际样本](https://github.com/QwenLM/Qwen/commits/main/?since=2023-07-28T16%3A00%3A00Z&until=2023-07-29T15%3A59%3A59Z)）；以下十个分支过滤均实际 200，`.payload.commitsRefRoute.filters` 核对时区边界、`commitGroups=[]`。它们只补明定分支，不代表版本发布、明定范围之外的分支或整个机构。

| 来源 | 实际范围、错误及停止点 |
| --- | --- |
| Qwen | `qwenlm.github.io/` 精确 CDX 空；`QwenLM/Qwen`、`QwenLM/Qwen-VL` main。 |
| DeepSeek | `www.deepseek.com/` 精确 CDX 空；`deepseek-ai/DeepSeek-Coder:main`。 |
| Moonshot | `platform.kimi.com/blog` 精确 CDX 空；`MoonshotAI/.github:main`、`MoonshotAI/moonshotai.github.io:master`。 |
| Tencent Hunyuan | 暂停，未取主入口或任何备用。 |
| Z.ai | `www.zhipuai.cn/zh/research`、`docs.z.ai/release-notes/new-released` 的精确 CDX 空；`zai-org/ChatGLM-6B`、`zai-org/ChatGLM2-6B` main。 |
| Seed | `/en/research`、`/en/public_papers` 历史精确键重试 TLS；[官站英语 2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10)，`x-tt-locale: en-US`，10+1、token 0→10、末页 `has_more=false`；当前 `article_type=2` 以 en-US/zh-CN 年筛均 `total=0`。 |
| Baidu ERNIE | `ernie.baidu.com/blog/zh/` 精确 CDX 重试 TLS，现行博客不能给出本窗；`PaddlePaddle/ERNIE` 的 `main` 与 `develop`。 |
| Xiaomi MiMo | [发行人 Q1 报告第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型在 2025-04，非小米历史所有研究。 |
| MiniMax | `www.minimax.io/blog`、`www.minimaxi.com/blog`、`agent.minimax.io/docs/techblog` 精确 CDX 重试 TLS；`MiniMax-AI/MiniMax-01:main`，发行人第 212 页只给模型/产品月级里程碑。 |

## 独立复核交接

1. 复算三个摘要的实取代表、窗首末和前后榜的 `<dt>` 主 ID 与登记窗口；不要扫 490/410 条窗外清单。
2. 查 RT-2 两个机构元日期和 v1 提交/注册边界、FAIR 同序与旧版本；14 日源按证据类型抽检停止范围，复核选编、精确 CDX、当前回填、分支提交的权限边界。
3. 定点核 Together 两树及卡片 diff，复核讨论时刻只能给仓已可见上界。仅在恢复首次发布的日锚时重开该项；未确日不进候选/Books。作者不签 §6。
