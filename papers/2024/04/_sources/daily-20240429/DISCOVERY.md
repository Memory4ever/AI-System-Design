# 2024-04-29 Daily：原始发现与停点

窗口为北京时间 2024-04-28（周日）。2026-12-03 12:38 起，限当天机构技术切片和定点触发。未扫描每周来源、未使用 Catchup、未访问暂停的混元及 OpenReview 路径。

## arXiv 官方公告边界

[官方排程](https://info.arxiv.org/help/availability.html#announcement-schedule)使用美国东部时间。美东周四 04-25 20:00 EDT 对应北京周五 04-26 08:00；下一常规批美东周日 04-28 20:00 EDT 对应北京周一 04-29 08:00。查两份恢复原榜的日期栏和完整尾页，不把两个邻日的宽榜变成逐项审阅队列。

| 官方原榜捕获 | 北京公告日期 | 新稿／跨列／修订 | 捕获原件 SHA-256 |
| --- | --- | --- | --- |
| [20240426024426](https://web.archive.org/web/20240426024426id_/https://arxiv.org/list/cs/new) | 2024-04-26 | 387／44／194 | `261f06c0c9d18a084f480a639f8e38d49e21953a80b7406fc366d872118903cb` |
| [20240429020235](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new) | 2024-04-29 | 323／43／237 | `2bb0e209be53f517e11059fb27c43d186e53efbba0339c58f3f41dd40355fcbf` |

两个具名日期查漏均只看身份，没有替邻日筛稿。[PLLaVA 原榜 #82](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new#item82) 与 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2404.16994)（04-29T01:22:04Z）归北京 04-29 的 arXiv 正文；[作者仓](https://github.com/magic-research/PLLaVA#-updates)另将 code/models/datasets 发布标为 04-24。AdvPrompter 二手日期 04-28 不采用，[原榜 #29](https://web.archive.org/web/20240429020235id_/https://arxiv.org/list/cs/new#item29)与 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2404.16873)（04-29T01:19:19Z）支持北京 04-29 公告；只记录身份与归日，不记录攻击操作、配置或复现。

## 每日来源检查边界

使用 `scope-*` 中官方网页与当次具名原页。日期查询限定 `2024-04-28`／`April 28, 2024`／中文当日，主题限模型、训练、推理、平台、Agent 与多模态机制；辅助搜索仅到首次返回的具名线索或可见目录边界，媒体与模型榜单不用于定日。

- [OpenAI RSS](https://openai.com/news/rss.xml)的日段为 04-24～05-02，目标日无条目；04-29 的 [Financial Times 内容合作](https://openai.com/index/content-partnership-with-financial-times)不作为本窗发布。Anthropic [对齐目录](https://www.anthropic.com/news?subjects=alignment)只用作引导，定点的 Circuits 原件 `datePublished=2024-04-26T00:00:00Z`。DeepMind p8/p9 的可见四月卡原页标 04-19；Google Research 四月档止于 04-23。Meta 博客 p8 可见 04-18 与 04-25 时段，另做 AdvPrompter 身份补查，未取得窗内原始发布。Qwen p7 的 04-25／05-11 夹核与 Max 快照独立核查见下。
- DeepSeek 官网／API 日志及 VL/V2、Kimi 博客（最后至 05-29）和组织仓、Z.ai 现行研究入口与发布记录、ERNIE 官方博客/仓、MiniMax 中英文和 Agent 技术目录均未复原目标日完整切片；各自只按具名线索和实际可见范围停止。MiMo 首代仓和 2025 论文排除来源尚未出现的日期。
- Seed [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) token 0/20/40 实返 19/18/10（`total=52`），[2024 博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) token 0/20 返 2/0（`total=31`），双方到 `has_more=false`、`next_page_token` 为空。实取 49 条的 `ArticleMeta.PublishDate` 毫秒转 +08:00 无 04-28 名义日期；04-29 的 PLLaVA 是名义邻项，只回查其身份。没有用这一结果覆盖缺行。

## 具名处置及评审抽查

| 材料 | 时间、技术差异及取舍 |
| --- | --- |
| [Candle #2136](https://github.com/huggingface/candle/issues/2136) 与 [mistral.rs #238](https://github.com/EricLBuehler/mistral.rs/pull/238) | GitHub 页面嵌入 `createdTime` 显示 PR 为 04-28T06:03:15Z，首个可读 [`58fe2bc`](https://github.com/EricLBuehler/mistral.rs/pull/238/commits/58fe2bcfb57a15643f047a83e28fe4327ba62cb8) 是同一原型；issue 开帖 04-28T09:15:17Z，补充讨论 `2081524426` 04-28T15:40:58Z，均属于窗口。相同低比特存储下改变 runtime GEMM 路径是可核具体差异。仅接受有限 Prefill 对照和转换成本，后加分支不可倒填该阶段。[Candle #2137](https://github.com/huggingface/candle/pull/2137)的 `createdTime=2024-04-28T17:04:17Z`、`mergedTime=2024-04-28T18:05:05Z`，[mistral.rs 后续补报](https://github.com/EricLBuehler/mistral.rs/pull/238#issuecomment-2081624082)04-28T19:41:11Z，均已属于北京 04-29。 |
| [Hyper-SD 作者 workflow #21](https://huggingface.co/api/models/ByteDance/Hyper-SD/discussions/21)，[新闻 #22](https://huggingface.co/api/models/ByteDance/Hyper-SD/discussions/22) | #21 出现 04-28T11:28:03Z，合并 12:15:58Z；#22 合并 12:16:34Z。[`d927be1` 精确目录](https://huggingface.co/ByteDance/Hyper-SD/tree/d927be114f8dbfcd3e3c1525be00d62ab7efb4fc/comfyui)增 SDXL 与 SD1.5 各一个 workflow JSON，连 `LoraLoaderModelOnly → TCDModelSamplingDiscrete → SamplerCustom`，交接 model/sampler/sigmas，非新 kernel 或参数文件。[此前的作者用法](https://huggingface.co/ByteDance/Hyper-SD/blob/c4334b4cc4edd748b7d2c693d09a4e23213e7097/README.md)已展示同统一 LoRA 及 TCDScheduler 跨步使用，新增的是工作流接入；没有新约束实验或新的 diffusion 训练/采样判断，不重复收。 |
| [llama.cpp #6955](https://github.com/ggml-org/llama.cpp/issues/6955) | 首帖 04-28T01:26:07Z，窗内两个回复 10:49:40Z、15:36:33Z 指出 seed 未锁定；首帖 server 与 CLI 的控制输入和采样参数亦未对齐。其 04-28T20:27:03Z 才报告加 seed（北京 04-29）且示例的 `top_k` 依然不同；后来又同时换文件与运行版本，不能归因模板、权重或已复现缺陷。 |
| [TensorRT-LLM #1510](https://github.com/NVIDIA/TensorRT-LLM/issues/1510) | 首帖 04-27T19:38:41Z（本窗），Llama2 7B 在开发构建、A6000、INT4/TP/PP 与 Python session 的组合下报错。未给出固定 TP/PP、格式、版本的完整同条件对照；下一回复 04-28T16:54:05Z 已属北京 04-29。不是本窗修复或一般服务行为。 |
| [NVIDIA 教程官方记录](https://developer.nvidia.com/blog/wp-json/wp/v2/posts/81223) | `date_gmt=2024-04-28T18:07:15` 且 HTML `datePublished` 同值，落北京 04-29 02:07:15。[同题官方论坛](https://forums.developer.nvidia.com/t/turbocharging-meta-llama-3-performance-with-nvidia-tensorrt-llm-and-nvidia-triton-inference-server/290486)的 topic `created_at=2024-04-22T16:07:16.399Z` 说明论坛线索更早，不独证当时逐字页面内容。教程展示现存 engine/plugin/ensemble，用法不把安装版本、精度文字与实际命令口径的差别解释成新实现或基准。 |
| [Ollama v0.1.33](https://github.com/ollama/ollama/releases/tag/v0.1.33) | 正式发布的 `relative-time datetime=2024-04-28T17:51:17Z` → 北京 04-29 01:51:17。精确[调度源](https://raw.githubusercontent.com/ollama/ollama/v0.1.33/server/sched.go)区分一 runner 多请求与多个 runner 同驻；`GetRunner` 在把 `opts` 复制到请求之后才修改局部 `NumCtx`，不能据此认定排队请求已乘并行数。只作窗外路由，不引入本日候选。 |
| [HFL Chinese-LLaMA-Alpaca-3](https://github.com/ymcui/Chinese-LLaMA-Alpaca-3/releases/tag/v1.0) | 作者基座 [HF 提交树 `45418de`](https://huggingface.co/hfl/llama-3-chinese-8b/tree/45418dec4493e8a6826bf68e3b5996320135f57a) Git 日期 04-28T10:30:34Z，已有四个分片；[作者正式新闻](https://github.com/ymcui/Chinese-LLaMA-Alpaca-3#新闻)标 04-30 发布。可见 Git 工件不能证明当时公开；已知差异是同词表的中文适配和 LoRA＋部分全量权重训练，没有本窗公开的受控机制对照，不作当日模型候选。 |
| [Qwen-Max-0428](https://qwenlm.github.io/blog/qwen-max-0428/) | 官方博客标 05-11，公开的是模型名称、API、演示与同量级产品评测；官方 Model Studio 版本目录和日期后缀并不能绑定 04-28 的公开事件。即使改变可用日，也不使缺少训练/推理机制的发布进入技术候选。 |

以上只留一个经证据约束的当日技术候选；其余是具名的日期、重复、贡献和证据边界抽查，不将明确排除形成永久待办。
