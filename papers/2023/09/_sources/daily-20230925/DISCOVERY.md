# 2023-09-25 Daily：2023-09-24 来源窗

北京时间 2023-09-24，UTC `[2023-09-23T16:00:00Z,2023-09-24T16:00:00Z)`，美东夏令时从周六 12:00 到周日 12:00，不含右界。机构与本窗分发独立判定；不调用 Catchup、不访问暂停来源。

## arXiv

- [同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)下周日 20:00 EDT 对应北京周一 09-25 08:00，不在本窗。[CS new 09-24～25 exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230924&to=20230925&output=json)返回空；[可读前邻回放](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)为 09-22 三栏，[下一可得 CS new 回放](https://web.archive.org/web/20230930133330id_/https://arxiv.org/list/cs/new)三栏为 09-29，末号 582。均仅定点核栏头和停止边界，不将旧/未来页转为本窗题摘队列。
- [DataCite 2309 窗内登记](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-23T16%3A00%3A00Z+TO+2023-09-24T16%3A00%3A00Z%5D&page%5Bsize%5D=1)为 0，[次窗对照](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-24T16%3A00%3A00Z+TO+2023-09-25T16%3A00%3A00Z%5D&page%5Bsize%5D=1)为 728。检索仅用于发现分母和查漏，不是各主题全量或版更分母。同期官方 Blog 的 UTC 日期 API 回 `[]`，不是无异常的单独证据。
- 具名日期反证：[Embers v1](https://arxiv.org/abs/2309.13638v1)的唯一提交为 09-24 13:35:28Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.13638)为 `arxiv.content/findable`、09-26 02:20:38Z；依次窗之后的最早名义公告与确切登记可限到北京 09-26，不是本窗研究材料。

## Qwen 的工件日期不是可见性

| 证据 | 所支持的命题 |
| --- | --- |
| [14B Hub API](https://huggingface.co/api/models/Qwen/Qwen-14B/commits/main)、[Chat Hub API](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main) | 返回 30、34 条。初始提交分别为 09-24 03:28:41Z、03:27:58Z；`upload model` 约 10:01、10:07Z，模型配置可按相同 commit 核对。 |
| [7B 主分支](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[VL](https://huggingface.co/api/models/Qwen/Qwen-VL/commits/main) | 7B/Chat 可见主线最早提交恰为 09-24 的模型更新，不能把分支历史重置解读成 7B 首发；VL 返回 33 条本窗无提交。 |
| [作者 News](https://github.com/QwenLM/Qwen#news-and-updates)、[14B 模型讨论](https://huggingface.co/api/models/Qwen/Qwen-14B/discussions?p=0)、[Chat 模型讨论](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/discussions?p=0)、[Int4](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat-Int4/discussions?p=0) | 作者明确标 09-25；可见编号 #1 的时间分别为 09-25 08:46:32Z、04:42:03Z、11:02:19Z。日期给出公开痕迹上界，不从无更早讨论证明此前一定私有。 |
| [Chat 模型 CDX](https://web.archive.org/cdx/search/cdx?url=huggingface.co%2FQwen%2FQwen-14B-Chat&from=20230924&to=20230926&output=json) | 只返回 09-26 08:31:37Z；当前 Hub 的 `private=false` 不能回溯 09-24 的可见性，此项不抢先记公开日期。 |

确版配置对读限层数、表示宽度与位置元数据，不运行模型。无证据说 14B 的 8192 配置等于所有任务有效长度；本窗未借当前 README 回填训练条件。

## 表外发布

- [PyPI](https://pypi.org/)按各包 `/pypi/<name>/json` 的每版本最早 `upload_time_iso_8601` 查 UTC 窗。vllm、transformers、accelerate、optimum、llama-cpp-python、text-generation、langchain、openai、tiktoken、llama-index、guidance、semantic-kernel、sentence-transformers、peft、trl 共 15 项，均无当窗版（首组为两日查询后截本日）；不是 GitHub commit、HF 可见性或全生态检查。
- 09-24 的媒体编译优化线索回到 [2309.07062](https://arxiv.org/abs/2309.07062)，已有早版，二手复述不作独立修订。其余机构的历史缺口及实际停止点以日报 §2 为准。

## 机构目录与工件

- Anthropic [作者 Newsroom 历史段](https://www.anthropic.com/news?subjects=alignment)的两侧原稿是 [09-23 Claude 长文实验](https://www.anthropic.com/news/prompting-long-context)及 [09-25 Amazon 合作](https://www.anthropic.com/news/anthropic-amazon)，分别核作者 Published 字段。两侧材料不作本窗候选。
- [Google Publications exact CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20230923&to=20230926&output=json)给出 09-23 20:08:06Z 和 09-25 12:48:39Z；分别回放 HTML，前者在本窗、后者为近邻，两者 CDX digest 相同。从回放 HTML 的引用恢复[原刊目 JSON](https://web.archive.org/web/20230923200806id_/https://research.google/static/data/publications-66674a24c0b34dbc2ce627b3313b5f54b0c1c07b95aff92a9aa1e20305073a98.json)：15,017 条，`year==2023` 413 条。目录没有日级公告字段。只浏览标题包含 language/foundation models、context window、Transformer、diffusion、RAG、MoE、efficient inference、distributed training、serving、agent 的 35 条，不把 413 条变成题摘队列。定点对读 LinguisticLens [2305.11364](https://arxiv.org/abs/2305.11364)（v1 五月、v2 09-27 才提交）、LayoutGPT [2305.15393](https://arxiv.org/abs/2305.15393)（v1 五月、v2 十月）、DiffSeg [2308.12469](https://arxiv.org/abs/2308.12469)（v1 八月、v2 十一月），均不从目录归责成 09-24。只有作者带日索引或具名原件能重开日级缺口；Google 9 月博客和 DeepMind 出版页另按可见目录判断。
- GitHub REST commits 精确查 `since=2023-09-23T16:00:00Z`、`until=2023-09-24T16:00:00Z`、`per_page=100`，QwenLM/Qwen、QwenLM/Qwen-VL、zai-org/ChatGLM2-6B、zai-org/ChatGLM-6B、PaddlePaddle/ERNIE、facebookresearch/llama、anthropics/claude-cookbooks、MoonshotAI/.github 与 MoonshotAI/moonshotai.github.io 各返回空数组；只证这些公开主线未列提交，不否定其它分支、私有变公开、仓外工件。另复核 [智谱 32K](https://huggingface.co/api/models/THUDM/chatglm2-6b-32k/commits/main)、[ChatGLM-6B](https://huggingface.co/api/models/THUDM/chatglm-6b/commits/main)和 [ChatGLM3-6B](https://huggingface.co/api/models/THUDM/chatglm3-6b/commits/main)返回 9、50、45 条，按本窗均无提交，ChatGLM3 的可见最早记录是 10-25。
- [Seed 2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)：前端 `x-tt-locale: US`、type 1 实得 11 项、`total=11`、`has_more=false`；北京时间没有 09-24 标日。US type 2 技术博客返回空，不能作历史发布零命中。百度[千帆平台更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)读明示 2023 年的表，09-22 与 09-25 夹窗；2024 年表中的 09-24 是另一年。
- [Kimi Blog exact CDX](https://web.archive.org/cdx/search/cdx?url=platform.kimi.com%2Fblog&from=20230923&to=20230926&output=json)与 [FAIR 出版 exact CDX](https://web.archive.org/cdx/search/cdx?url=ai.meta.com%2Fresearch%2Fpublications%2F&from=20230923&to=20230926&output=json)为空；[MiniMax Blog exact CDX](https://web.archive.org/cdx/search/cdx?url=www.minimax.io%2Fblog&from=20230923&to=20230926&output=json)初查超时，独立重试返回空 JSON。Kimi 的两份最早可切分公开仓以及 MiniMax 官档所指 2023-11 服务痕迹仅作具名边界，不把不可见历史当作没有历史。
