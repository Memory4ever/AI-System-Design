# 2023-07-31 Daily：原榜、来源与复核交接

作者：Wegener。北京时间 07-30 00:00 到 07-31 00:00（右端不含），即 UTC `[2023-07-29 16:00:00, 2023-07-30 16:00:00)`、EDT 周六中午到周日中午。按本日首次查询及实取原件判断；未用 Catchup、未查暂停源、未写任何别日或共享文件。

## 同期公告和补检

[精确 `cs/new` 同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230729160000&to=20230730155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest)：104 次 HTTP 200 捕获索引。`F25B2LMDH3GKPXZ2BIW7TSNY7B3BCKTI` 30、`4YW3GF6OXARSDSBYAH7ZQCC5IIX5HUKR` 21、`ZYRVQIAJRSNOQXKNSRSSJWX5ALUFOYEY` 53。对每个 `<dt>` 仅取 `title="Abstract"` 的主 `/abs/` ID、按 ID 去重，不统计说明链接；以 LF 连接原序、不加尾 LF。旧榜 SHA-256 `225713d2ce28695bd66aa920303952db0290bcb6df20854c84e62946b55efe92`；新榜 `99d48edff2c5f1e6e14b6e704f9f05e3f1f19a539981516b6b43a956ba86dfc8`。

| UTC 回放捕获 | 实取公告标题 | New / Cross / Replace | 原始回放 |
| --- | --- | --- | --- |
| 窗前 07-29 15:28:11 | Fri, 28 Jul 23 | 273 / 48 / 169 = 490 | [窗前](https://web.archive.org/web/20230729152811/https://arxiv.org/list/cs/new) |
| 窗内 07-29 22:48:23；07-30 15:02:25、15:18:03、15:49:14 | Fri, 28 Jul 23 | 各 273 / 48 / 169 = 490 | [窗内较早同榜](https://web.archive.org/web/20230729224823id_/http://arxiv.org/list/cs/new) · [F25 组尾](https://web.archive.org/web/20230730150225id_/https://arxiv.org/list/cs/new) · [4YW 组尾](https://web.archive.org/web/20230730151803id_/https://arxiv.org/list/cs/new) · [ZYR 组尾/窗尾](https://web.archive.org/web/20230730154914id_/http://arxiv.org/list/cs/new) |
| 窗后 07-30 16:48:05、07-31 00:02:30、00:33:16 | Fri, 28 Jul 23 | 各 273 / 48 / 169 = 490 | [近窗后](https://web.archive.org/web/20230730164805/http://arxiv.org/list/cs/new) · [00:02](https://web.archive.org/web/20230731000230id_/http://arxiv.org/list/cs/new) · [00:33](https://web.archive.org/web/20230731003316/https://arxiv.org/list/cs/new) |
| 窗后 07-31 00:48:29、01:17:37 | Mon, 31 Jul 23 | 各 224 / 34 / 152 = 410 | [00:48](https://web.archive.org/web/20230731004829id_/http://arxiv.org/list/cs/new) · [01:17](https://web.archive.org/web/20230731011737/https://arxiv.org/list/cs/new) |

表中均实取 HTTP 200、对应 `Memento-Datetime`、三段齐。首捕获 07-29 16:16:04 的本轮回放不完整，不用其截断条目计数；同摘要以 22:48:23 和 15:49:14 的完整实取补足。[官方历史规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的周日 20:00 EDT 名义批次落在北京时间 07-31 08:00；与实取快照的换榜区间不是同一字段。不把窗前已见的旧榜或窗后新榜扩大为本窗按模型、训练、推理、视觉/机器人、检索/Agent 分层候选。[DataCite `arxiv.content` 同窗 `registered` 原查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-29T16%3A00%3A00.000Z+TO+2023-07-30T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)：`data=[]`、`total=0`/`totalPages=0`、无下一页；不能单独排除不产生初次登记的修订或站外首发。

## 具名原件和处置

- **Together LLaMA-2-7B-32K。** [仓时间线](https://huggingface.co/api/models/togethercomputer/LLaMA-2-7B-32K/commits/main)给 `3a0ec146` 提交 07-30 15:52:32Z（北京 23:52:32）。对读 [旧 raw 卡片](https://huggingface.co/togethercomputer/LLaMA-2-7B-32K/raw/dee7ede56b6e7ea37d3120c047f02f4749cf83e5/README.md)、[确版 raw 卡片](https://huggingface.co/togethercomputer/LLaMA-2-7B-32K/raw/3a0ec1464e1f647518afc17f289e9d966862c0b8/README.md)及两棵 API 文件树：12 路径只有 README OID 改变，模型代码、配置、tokenizer 和权重未变。`Inference` 示例的 `AutoTokenizer.from_pretrained` 加 `add_bos_token=False`。按卡片指定的 [Transformers v4.31.0 `LlamaTokenizer`](https://github.com/huggingface/transformers/blob/v4.31.0/src/transformers/models/llama/tokenization_llama.py#L249-L261)实际构造，禁用该开关会去掉自动 BOS，不等同删除调用者已显式提供的标记。窗外 [Tokenizer 配置确版](https://huggingface.co/togethercomputer/LLaMA-2-7B-32K/commit/fac2da1d5bdd913915d1cd510f4b570d647b660b)才新增 `add_bos_token:false`，记录 07-30 16:14:12Z（北京 07-31 00:14:12），后续 README 移除显式参数；两者不回填。本窗是一行说明改动，不是默认行为、权重、训练或长程质量更新；同仓 [平台原始讨论](https://huggingface.co/api/models/togethercomputer/LLaMA-2-7B-32K/discussions/1)已在 07-29 02:24:53Z 出现，更不可能是本窗仓首次公开。只采用源代码和制品差异，不把提交时间叫公开生效时刻或社区评论当效果证据。
- **llama2.c。** [官方 PR #179](https://api.github.com/repos/karpathy/llama2.c/pulls/179)创建 07-30 05:57:02Z，合并 08-01 16:01:51Z。对照[起始补丁](https://github.com/karpathy/llama2.c/commit/cddb05d5b28345f0d7334b2b8a835e8d03135868.patch)、[映射接口补丁](https://github.com/karpathy/llama2.c/commit/6b6ed3db97fb3f612c6015cbaa2439cc78097abc.patch)和[清理补丁](https://github.com/karpathy/llama2.c/commit/b63dfd596ffe37ec5e99a805066d38b936f24c92.patch)：在该 Windows loader 用更宽的长度/文件定位接口，把 mmap 偏移和映射范围传为高低字段，移除原 32 位分支，不改变 checkpoint 格式、CPU/GPU 执行模型或质量。历史主分支查询能返回后来被合入、提交钟在本窗的 OID，并不证明它们当时已在主线。相关 [#175](https://api.github.com/repos/karpathy/llama2.c/pulls/175) 07-29 22:55:56Z 开启，08-01 16:02:35Z 才合并，内容是 win64 的 MinGW CI 编译目标，不能当运行大权重对照。[OpenMP #166](https://api.github.com/repos/karpathy/llama2.c/pulls/166)提交早于本窗且未合并；本窗 [review](https://github.com/karpathy/llama2.c/pull/166#pullrequestreview-1553521856)是对旧补丁的实现范围提问，不是发布或可比性能实验。按贡献门槛，局部平台宽度适配、CI 接入和该条评论不提供新的长期运行时机制或经核验的可行性边界；该理由不以「PR 未合并」否认所有提案价值。
- **Google / DeepMind。** [7 月博客原档](https://research.google/blog/2023/07/)与 `?page=2` 同九卡，DeepMind [旧年份新闻段](https://deepmind.google/blog/page/11/)检查最近相关 VLA 的[作者原文](https://blog.google/innovation-and-ai/products/google-deepmind-rt2-robotics-vla-model/)，`datePublished=2023-07-28T09:00:00+00:00`，为北京时间 07-28，不移日期、不补扫已归属材料。同窗 [Publications 回放](https://web.archive.org/web/20230730121647/https://research.google/pubs/)取到 200，声明 `publicationsJsonPath`。实取[该路径实际回放](https://web.archive.org/web/20230730121647if_/https://research.google/static/data/publications-540be8b76adec2e1792bc159fb497997682792fac2c9db42b591dd3730f458f5.json) HTTP 404，返回 Wayback 未归档页；字面路径的 CDX 回查为空、当前原站路径亦 404。不是 2023 原站后端状态，不声称书目当时为空。`research.google.com/pubs/` 与 DeepMind 现 Research/旧 `research/publications` 精确窗 CDX 空；仅恢复有日书目或具名作者原件才重开缺口。
- **Meta / FAIR。** 同窗根页 CDX 四个 200 索引；可取 [07-29 16:12:00Z](https://web.archive.org/web/20230729161200id_/http://research.facebook.com/)和 [07-30 15:46:13Z](https://web.archive.org/web/20230730154613if_/https://research.facebook.com/) 首末、两个中间未取成功。两份同序六卡（多人动画、Animated Drawings、检索、硬盘预测、Straight Flows、姿态引导生成），slug 原序 LF 无尾 LF SHA `d683b96db535e86db48a472503992fc35f96fe10818cbbf22c32b5126d1855e4`。具名[多人互动作者稿](https://arxiv.org/abs/2305.20041)与[姿态引导作者稿](https://arxiv.org/abs/2303.17598)都早于本窗；不以卡片捕获为首发。[Llama 2 原始公告](https://about.fb.com/news/2023/07/llama-2/)页面发布字段 `2023-07-18T09:00:23-07:00`，本窗没有以媒体重述作技术或许可更改。独立旧 FAIR Publications 与旧/现 AI Research 精确档为空，不能由精选证明全覆盖。

## 机构切片与停点

CDX 均用同一 UTC 前后界、精确 URL、HTTP 200，不以失败当空。OpenAI 实重筛 RSS 1,481 条，窗内 0，邻接 07-26 07:00Z Frontier Model Forum 与 08-01 07:00Z workshop proceedings；Anthropic 实取 2024-01-17 旧 News 原页后按其 `publishedOn` 重裁，07-26、08-08 之间无项，只支持该 News 时段。

作者仓统一用 `since=2023-07-29T16:00:00Z&until=2023-07-30T15:59:59Z` 的 [GitHub HTML 提交筛](https://github.com/QwenLM/Qwen/commits/main/?since=2023-07-29T16%3A00%3A00Z&until=2023-07-30T15%3A59%3A59Z)，实取十个分支，嵌入 `.payload.commitsRefRoute.filters` 日期一致、`commitGroups=[]`。只检查给定分支，不代理同机构其它发布。

| 日源 | 可复查停止范围 |
| --- | --- |
| Qwen | `qwenlm.github.io/` CDX 空；`QwenLM/Qwen` 与 `QwenLM/Qwen-VL` main。 |
| DeepSeek | `www.deepseek.com/` CDX 重试 TLS；`deepseek-ai/DeepSeek-Coder:main`。 |
| Moonshot | `platform.kimi.com/blog` CDX 重试 TLS；`MoonshotAI/.github:main`、`MoonshotAI/moonshotai.github.io:master`。 |
| Tencent Hunyuan | 暂停，无主入口及备用访问。 |
| Z.ai | `www.zhipuai.cn/zh/research` 重试 TLS、`docs.z.ai/release-notes/new-released` CDX 空；`zai-org/ChatGLM-6B`、`zai-org/ChatGLM2-6B` main。 |
| Seed | `seed.bytedance.com/en/research` CDX 空；`/en/public_papers` 重试 TLS。[现行英语论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10)以 `x-tt-locale: en-US` 回 10+1、token 0→10、末页 `has_more=false`；最近北京日期为 06-13 与 08-28。Blog `article_type=2` 同年 en-US、zh-CN 实取均 0、无后页，只支持回填范围。 |
| Baidu ERNIE | `ernie.baidu.com/blog/zh/` 历史精确 CDX 重试 TLS；`PaddlePaddle/ERNIE` main、develop。 |
| Xiaomi MiMo | [发行人报告第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)最早的开放 MiMo 推理模型 2025-04，只指该模型线。 |
| MiniMax | `www.minimax.io/blog`、`www.minimaxi.com/blog`、`agent.minimax.io/docs/techblog` 精确 CDX 均重试 TLS；`MiniMax-AI/MiniMax-01:main`；[发行人第 212 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)只给月级主要事件。 |

## 独立复核交接

1. 优先重取 104 条索引的三组尾和两个窗外首末边界、复算主 ID；看 08:33 旧榜、08:48 新榜，但不推精确全站生效时刻，不扫描两批窗外论文。
2. 核 Google 壳中实际后端链接和 Wayback 404；抽核 FAIR 首末卡、具名旧稿与其余机构 14 行的覆盖、日期与缺口。可日裁原件未获得的行不写全量阴性。
3. 对读 Together 精确卡、Tokenizer 配置的真差异及边界两个提交字段，核 llama2.c 公共 PR 与确切 merge 记录，不把文档、公开提案或评论写成发布。若通过，非作者可签本窗 0 确认候选与 Books 无变更；作者不签。
