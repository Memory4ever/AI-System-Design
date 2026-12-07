# 2024-04-07 Daily 原始发现与筛选

报告日 2024-04-07；公开日期窗为北京时间 2024-04-06；核验执行时间 2026-12-03T10:50:44+08:00。按当前主线筛模型/训练、推理、平台、多模态/World Model/VLA 与 Agent 的公开事件。无 Weekly、Catchup 或暂停入口访问。复用的是前序已恢复的**官方原件**，按当日字段重检，不沿用其他报告的判断。

## arXiv：从日程、原榜和具名记录分辨提交与公开

[官方日程](https://info.arxiv.org/help/availability.html)和[项目采用的历史规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)给出美东周四和周日 20:00 两侧公告；2024-04-04 和 04-07 使用 EDT（UTC−04:00），即北京 04-05、04-08 08:00 的常规日程。北京时间 04-06 周六不在其中。原榜用页内标签、New/Cross-list/Replacement 三组及末端全集计数定位，而非快照抓取时刻：

| 原榜组标签 | 官方榜捕获 | New / Cross / Replacement | 本地原始回包 SHA-256 |
| --- | --- | ---: | --- |
| Fri, 5 Apr 24 | [20240405043353id_](https://web.archive.org/web/20240405043353id_/https://arxiv.org/list/cs/new) | 339 / 39 / 235 | `2defd92f6878d5a6a89e0f9d408a2c2bef1c5d05ec39e853cc6684d572d694b2` |
| Mon, 8 Apr 24 | [20240408225509id_](https://web.archive.org/web/20240408225509id_/https://arxiv.org/list/cs/new) | 252 / 25 / 213 | `c741a8662bdc4a91d1d3f550b32a098951b841834add39e5d22b94c2b5528626`（gzip 原回包） |

夹核支持本窗没有**常规** CS 公告批。项目主题为 CL/LG 的模型、长上下文、训练；AI/IR/MA 的检索、推理和协作；CV/RO 的多模态基础模型与动作闭环；DC/AR/PL/OS/PF 的并行、调度、编译和 GPU kernel。相邻榜不展开成逐论文队列。未运行宽 API/Catchup。唯一具名例外线索有直接原榜归属，因而未以 DataCite 全量登记推断当天发布量，也不声称不存在个别其他发布渠道。

[2404.04633v1](https://arxiv.org/abs/2404.04633v1) 的完整题摘提出量化上下文和预训练先验作用的度量，可能关联 Ch75/76 的上下文证据边界，但第三方 [Papers 卡](https://huggingface.co/papers/2404.04633)的 `Apr 6` 对应 arXiv 版本史 `Sat, 6 Apr 2024 13:46:53 UTC` 的**提交**。用 [04-09 CS 原榜](https://web.archive.org/web/20240409041802id_/https://arxiv.org/list/cs/new#item180)只查 `2404.04633`，New 第 180 条命中。尚未找到本窗更早作者全文，ACL 正式稿在后；不以两榜间的日期直觉归入 04-06，也不为本窗审阅窗外论文。

## 机构原件与范围停止点

补检限当前可识别的 04-05～04-08、`2024-04-06` / `April 6, 2024` / `2024年4月6日` 变体，限定官方域和技术主题（`LLM / LLM inference / training / multimodal / model release / architecture / Agent`）。搜索入口只查返回的首批具名线索再回原件，不从结果数推断覆盖。未复查暂停条目或医学、科学应用邻项。

| 入口 | 本窗实查切片、字段和停点 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml)按 XML `item/pubDate` 转北京时间：04-04 fine-tuning API、04-05 Klarna、04-14 OpenAI Japan、04-20 Instruction Hierarchy；目标日无条目。仅以 `pubDate` 定日期，不把 RSS 的 00:00 GMT 写成真正公开时刻；[Research](https://openai.com/research/)及限定技术词补查未有具名本窗原件。 |
| Anthropic | [Research](https://www.anthropic.com/research)和 [Alignment 新闻档](https://www.anthropic.com/news?subjects=alignment)的旧卡片；窗前 04-02 原始可靠性文章作日期锚点，不涉及其操作性内容；限当窗研究、模型与 Agent 相关词，不将现行索引作公开档案。 |
| Google | [DeepMind News p9](https://deepmind.google/blog/page/9/)的 2024 年可见历史段用 3 月 SIMA 和 4 月 [AI 助手研究](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/)限定，后者原帖日期 04-19；[Google Research 三月](https://research.google/blog/2024/03/)与[四月](https://research.google/blog/2024/04/)停在 03-29 / 04-09 的相邻博客日期；只在[发表页](https://research.google/pubs/)定点补当天训练/模型线索，不遍历出版目录。 |
| Meta / FAIR | [Blog p8](https://ai.meta.com/blog/?page=8)旧切片的 03-20 SceneScript 至 04-11 OpenEQA；[MTIA](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/)官方正文 04-10，是独立窗外发布，不加入本日报。 |
| Qwen | [Blog p8](https://qwenlm.github.io/blog/page/8/)保留 `2024-04-02 13:33:00 +0800` 的 [32B 技术正文](https://qwenlm.github.io/blog/qwen1.5-32b/)。以 [base](https://huggingface.co/api/models/Qwen/Qwen1.5-32B/commits/main) 与 [chat](https://huggingface.co/api/models/Qwen/Qwen1.5-32B-Chat/commits/main) 官方 API 日期定点比对；权重各自落北京 04-03、04-04，两个提交列表均无 04-06 记录。另核 [chat 卡修订](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/commit/12ff7e0f3c07a27f57b94aa0028525ef30702140)：`2024-04-04T17:06:27Z` 是北京 04-05，撤去 DPO 的一条评价反侧叙述，并无新对照、权重或更换目标，不以删文推断反侧已消失。 |
| DeepSeek | [官网](https://www.deepseek.com/)及[官方日志](https://api-docs.deepseek.com/updates/)的旧端和 [VL](https://github.com/deepseek-ai/DeepSeek-VL)至 [V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)具名原件只作边界；现有入口不能证明本日目录。 |
| Moonshot | [平台博客](https://platform.kimi.com/blog)可见技术页旧端约 05-29，辅查[官方组织](https://github.com/MoonshotAI)和 2024 年初长上下文项目线索，不把仓库可见性当平台技术发布覆盖。 |
| 腾讯混元 | 暂停；未访问，不用替代入口。 |
| Z.ai | [研究目录](https://www.zhipuai.cn/zh/research)现行“全部”页、[发布说明](https://docs.z.ai/release-notes/new-released)以及 [GLM-4 官方仓](https://github.com/zai-org/GLM-4)、[CogView3](https://arxiv.org/abs/2403.05121)具名锚点；缺当日历史条目列表。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)、[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)，复用 `x-tt-locale: US` 原始响应；解析见下行。 |
| ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)可见项不能追到当日，[百度季度原件](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)只有季度级线索，不把公告或公司指标当技术原件。 |
| MiMo | [首代项目仓](https://github.com/XiaomiMiMo/MiMo)创建 2025-04-26；[作者技术报告](https://arxiv.org/abs/2505.07608)属 2025-05，本来源 2024-04-06 不适用。 |
| MiniMax | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)博客、[工程博客](https://agent.minimax.io/docs/techblog)和[组织](https://github.com/MiniMax-AI)当前可见目录未回到 04-06；具名 [abab6.5 原帖](https://www.minimax.io/news/abab65-series)为 04-17，不倒推当日为空。 |

Seed `sub_article_list` 数量：论文 token 0/20/40 分别 19/18/10（`total=52`），博客 0/20 为 2/0（`total=31`）；以 `has_more=false` 和空 `next_page_token` 停止，不通过换列或补造日期填补差额。将全部 49 个可见 `ArticleMeta.PublishDate` 毫秒按 +08:00 日期切片为零；论文末页可见 `ArticleID=75`（Magic-Me，03-20）与 `74`（Magic-Boost，04-09）分列前后。该零结果只适用于实返条目，不是完整覆盖。

## 具名按需触发、入选与代表性排除

从限定日期的 llama.cpp 计时/quantization 兼容线索回到[一个官方 commit 切片](https://github.com/ggml-org/llama.cpp/commits?after=22f281aa16f44d8f6ec2c180a0685ff27e04e714+804)，在显示为 `Apr 5–7` 的日期组内只复核下列具名 PR；GitHub 显示分组日期不代替 UTC merge。此次触发是具体的测量契约修正，不扫所有每日 tag、PR 或其他系统工程来源。较宽 API 请求遭 403，直接 PR merge timeline 和 exact commit/patch 可用，故可完成具名切片。

| 具名原件 | 日期与筛选处置 |
| --- | --- |
| [llama.cpp #6495](https://github.com/ggml-org/llama.cpp/pull/6495) | merge `2024-04-06T03:40:47Z`，北京 04-06 11:40:47；[最终 75cd4c7 patch](https://github.com/ggml-org/llama.cpp/commit/75cd4c77292034ecec587ecb401366f57338f7c0.patch)对比客户端入口、计数、统计量与服务端结束响应后入选。证据是实现差分，不能将先前 CI 延迟或吞吐数的变化归因于运行时。 |
| [llama.cpp #6472](https://github.com/ggml-org/llama.cpp/pull/6472) | merge `2024-04-06T14:31:33Z`；[57dd02c patch](https://github.com/ggml-org/llama.cpp/commit/57dd02c44b2a0eb79e28f6c5eb8242a5d2d3174d.patch)增加 GBNF parser/string-matching 集成测试及构建接线以固定既有行为；未改生成约束机制、未报告新失效边界。 |
| [llama.cpp #6500](https://github.com/ggml-org/llama.cpp/pull/6500) | merge `2024-04-05T18:34:53Z`，北京 04-06；[87e21bb patch](https://github.com/ggml-org/llama.cpp/commit/87e21bbacd830437ab653cf03b6f26d45c15395d.patch)使 `batched-bench` 可分别配置已有 `n_batch` / `n_ubatch`，未改调度或给出控制负载的差分实测。 |
| [llama.cpp #6504](https://github.com/ggml-org/llama.cpp/pull/6504) | merge `2024-04-05T18:41:38Z`，北京 04-06；[a8bd14d patch](https://github.com/ggml-org/llama.cpp/commit/a8bd14d55717754a1f48313a846a2b16fa998ad2.patch)为 Python GGUF writer 增加 `general.version`、`general.license` 写入方法，C++ 仅增加 `general.version` 键映射；未改变 license 义务、生产准入或 runtime compatibility 机制。 |
| [llama.cpp #6464](https://github.com/ggml-org/llama.cpp/pull/6464) | SYCL FP16 正确性信号，merge `2024-04-05T13:35:06Z`，北京 04-05 21:35；只处理日期，不重列为本窗修复。 |
| [BLOOM-6b4-clp-german 93d62ee](https://huggingface.co/malteos/bloom-6b4-clp-german/commit/93d62eec1e42bbe52d625e203f9599c01a8c992e) | [原提交列表](https://huggingface.co/api/models/malteos/bloom-6b4-clp-german/commits/main) `2024-04-06T11:11:50Z`；同[精确树](https://huggingface.co/malteos/bloom-6b4-clp-german/tree/93d62eec1e42bbe52d625e203f9599c01a8c992e)保留原 PyTorch bin 分片并增加 Safetensors 分片/索引，不是模型参数或训练/部署机制改变，无独立对照。 |
| [NeuralSynthesis-7B-v0.1 精确作者卡](https://huggingface.co/Kukedlc/NeuralSynthesis-7B-v0.1/blob/6cc3389eb2c1968e8b1355ee90135b9c769b4fa0/README.md) | [提交列表](https://huggingface.co/api/models/Kukedlc/NeuralSynthesis-7B-v0.1/commits/main)的初始 bundle `2024-04-06T03:51:51Z`，本窗作者卡 `04:04:56Z`。`model_stock` 配置复用已知算法组合四个模型；当窗卡没有贡献归因或适用边界，榜单补录 `2024-04-07T01:14:43Z` 不算本窗机制证据。 |
| [Llama-2-7b-hf-fine-tune-text2sql 精确工件](https://huggingface.co/TeeA/Llama-2-7b-hf-fine-tune-text2sql/tree/93f58b2d834e77db2d87e0a5eb0504b45912529c) | [提交列表](https://huggingface.co/api/models/TeeA/Llama-2-7b-hf-fine-tune-text2sql/commits/main)显示 04-06 `04:41:12Z` 上传模型、`07:04:21Z` 末次提交；实物为 adapter、tokenizer 等，当窗 README 是占位模板。文件上传未伴随新微调机制或可复查的对照。 |

停止条件：本窗 arXiv 常规批排定；固定源有界切片与具名工件已处置。预校准后没有扩大其他工程源；1 个家族进入证据，外部门槛与最终独立复核停点见[日报 §5/§6](../../07/README.md#5-缺口与下一步)。
