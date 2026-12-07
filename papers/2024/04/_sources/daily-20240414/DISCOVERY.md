# 2024-04-14 Daily：来源与首筛记录

- 报告日：2024-04-14；唯一材料窗：北京时间 2024-04-13。实际检查于 2026-12-03 11:30 +08:00 前后。
- 只检查每日来源与具名触发；不使用 arXiv Catchup、不扫描每周组、不触碰暂停的腾讯混元及 OpenReview 暂停条目或等效入口。AI for Science 不纳入。
- 主题切片：模型架构、优化及对齐、模型评价；多模态基础表示、生成、World Model/VLA；LLM 编译/通信、推理执行与平台；Agent/RAG/工具及闭环执行。区分正式公告、草案、合入、二进制发布与后续报道。

## 1. arXiv：先检查公告批次，再做题摘

北京时间 04-13 00:00 到 04-14 00:00，等于 UTC 04-12 16:00 到 04-13 16:00，即 EDT 04-12（周五）12:00 到 04-13（周六）12:00。[当时适用的公告表归档](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 和 [现行官方说明](https://info.arxiv.org/help/availability.html#announcement-schedule) 均显示周五、周六不发常规公告，New、Cross、Replacement 同一发布规则。Archive 保存的分类源页标题及分组和本窗的关系如下：

| 原始公告页（页签日期） | New / Cross / Replacement | 本窗处置 |
| --- | ---: | --- |
| [Friday, 12 April 2024](https://web.archive.org/web/20240412193638id_/https://arxiv.org/list/cs/new) | 334 / 54 / 233 | 对应 Thu Apr 11 20:00 EDT 的公告，在北京时间 04-12；不搬入周末。原件 SHA-256：`e8b9c7223a13d406ae7d752dcf543d93143a0a08de572e71d043c8921cbd1fc1` |
| [Monday, 15 April 2024](https://web.archive.org/web/20240415045515id_/https://arxiv.org/list/cs/new) | 276 / 34 / 224 | 对应 Sun Apr 14 20:00 EDT 的公告，在北京时间 04-15；不提前。原件 SHA-256：`60154b6d2f94f1448cb9f053691867409db88747c92f95ad13cc29d84d81bfe3` |

复查过程只读取页签、New/Cross/Replacement 的同日分组和停止位置；本窗没有可用于 cs.CL/LG/DC/AI 或 CV/RO/AR/PL/OS/PF/IR/MA 主题筛选的常规批次。表中数值是两个窗外完整页面的校核数据，不是本窗原始命中，不逐项打开或按 `submitted` 拖进本窗。其他独立渠道仍需各自的公开日期。

## 2. 每日机构入口的停止点

| 来源 | 原始入口、范围或边界 |
| --- | --- |
| SRC-OPENAI | 解析 [官方 RSS](https://openai.com/news/rss.xml) 的 `item/pubDate`，截取北京时间 04-09～04-17，唯一条目 [Introducing OpenAI Japan](https://openai.com/index/introducing-openai-japan/) 的原字段为 `Sun, 14 Apr 2024 00:00:00 GMT`，也与正文的 04-14 标签同日。并查看 [API Changelog 四月段](https://developers.openai.com/api/docs/changelog) 的邻接条目（04-09 GPT-4 Turbo with Vision API、04-15 Batch）及 ChatGPT release notes 的技术更新入口；产品社区讨论与模型机制分开。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 的 Alignment 切片均不给出 04-13 目录。用官方域及 04-12～04-14 临界日期按研究、Claude、Agent、evaluation 定点查找，复核最相关的 [04-09 模型说服力原件](https://www.anthropic.com/research/measuring-model-persuasiveness) 日期；不能以月外条目作历史列表。 |
| SRC-GOOGLE-AI | [Google Research 04 月档](https://research.google/blog/2024/04/) 限四月八卡，没有 04-13，夹在 04-12 与 04-16；[DeepMind 新闻](https://deepmind.google/blog/) 的春季第 9 页，SIMA（三月）至五月 ICLR 段之间只有一张四月月级卡，原页 [The ethics of advanced AI assistants](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/) 精确标 04-19。[Publications](https://research.google/pubs/) 用 `site:research.google/pubs "April 13, 2024" language models` 加日期边界补检，不把论文目录、晚发表或转载时间当首公开。 |
| SRC-META-AI | [官方博客第 8 页](https://ai.meta.com/blog/?page=8) 抽取日期卡，04-11 [OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/) 至 04-15 [Llama 2 应用案例](https://ai.meta.com/blog/llama-2-mathgpt-mathpresso-qanda-upstage-open-source-llm/) 无居中卡；核验后继的 [Llama 3 产品发布](https://about.fb.com/news/2024/04/meta-ai-assistant-built-with-llama-3/) 04-18。 |
| SRC-QWEN | [官方旧博客第 8 页](https://qwenlm.github.io/blog/page/8/) 从 [Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/)（04-02）到 [CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/)（04-16）无居中日期，以作者标注的原始帖子日期为准，不从最新跳转页判零。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 未取得历史列表；绕查 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release) 03-11～03-14、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news) 05-06、05-16 与 [官方 API 日志](https://api-docs.deepseek.com/updates/) 的命名/VL/MoE 线索，均不能代替 04-13 当日完整技术切片。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 列表最早日为 05-29；[MoonshotAI 项目索引](https://github.com/MoonshotAI) 按 Kimi、长上下文、Agent 具名定点，未补得 04-13 当期技术条目，不把后来 release 当成本日公告。 |
| SRC-TENCENT-HUNYUAN | 按暂停约束不进入，包括备用网址。 |
| SRC-ZAI | [官方研究入口](https://www.zhipuai.cn/zh/research) 未得到覆盖本日的日期切片；[release notes](https://docs.z.ai/release-notes/new-released) 以及 [GLM-4 项目更新](https://github.com/zai-org/GLM-4#project-updates) 定点排除跨年误读，注明 GLM-4-32B-0414 为 2025-04-14；GLM-4-9B 所示开源日为 2024-06-05。 |
| SRC-BYTEDANCE-SEED | 取 [Research Blog](https://seed.bytedance.com/en/research) 和 [Public Papers](https://seed.bytedance.com/en/public_papers) 的原目录缓存，按 `ArticleMeta.PublishDate`（毫秒）换算北京时间，再查看模型、训练、推理及多模态相关可见记录。类型 1 分三页（offset 0/20/40，状态 0，19/18/10 条，最终 `has_more=false`，声明 52）；类型 2（0/20 两页，2/0 条，第二页明确终止，另取 offset 40 仍空，声明 31）。不是无筛选地扫描整个年表；04-09～04-15 可见的 74、215 两条窗外，返回条数差列入缺口。 |
| SRC-BAIDU-ERNIE | [现行技术博客](https://ernie.baidu.com/blog/zh/) 与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 的 ERNIE 4.5/ERNIEKit 公开记录不是 2024 年档；使用官方域与 04-12～04-14 窗、文心/结构/推理/训练同义线索，未找到覆盖的历史切片。 |
| SRC-XIAOMI-MIMO | [小米 MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo) 和 [早期 MiMo 技术报告](https://arxiv.org/abs/2505.07608) 指向 2025 年，来源在本窗尚不存在；不据此否定小米其他研究。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 [项目索引](https://github.com/MiniMax-AI) 未提供跨本窗的技术历史页；官方域的 abab/长上下文/模型日期定点取得 [abab6.5](https://www.minimax.io/news/abab65-series) 的官方日期 04-17。 |

## 3. 触发的工程原件与代表性筛选

[Serving Concurrent Requests with Quantized LLMs](https://isaac-chung.github.io/blog/concurrent-requests) 作者页面标 04-13，全文解释已有 continuous batching、KV cache 和 vLLM/AWQ；崩溃归因是推测，性能数字转述他人，不是新的受控对照。这个证据只触发 **llama.cpp server 与运行时兼容** 的定点核查，文章本身排除。[维护者 #6229](https://github.com/ggml-org/llama.cpp/issues/6229) 在 03-22 已明确 continuous batching 已稳定，不是这日首次实现。

GitHub Search API `q=repo:ggml-org/llama.cpp is:pr merged:2024-04-12..2024-04-13 server`，`per_page=50`，一次返回 `total_count=5`；用每项的公开原件或 API `merged_at` 判合入事件。这里的日期宽筛跨两个 UTC 日，仅为覆盖北京时间边界；其余 release/PR 未成逐项队列。

| 对象 | 日期原字段或原件 | 处置及理由 |
| --- | --- | --- |
| [llama.cpp #6555](https://api.github.com/repos/ggml-org/llama.cpp/pulls/6555) | `2024-04-12T18:43:38Z` 合入，04-13 02:43:38 +08:00 | 入选。原有紧凑表示会让解析重复探索同一类路径；合入同时改了重复的表示及可接受字符串/数字边界，需分验实现与契约。记录的是精确合入，不拿 PR 草案日期替代。 |
| [llama.cpp #6515](https://api.github.com/repos/ggml-org/llama.cpp/pulls/6515) | `2024-04-13T09:33:52Z` 合入，04-13 17:33:52 +08:00 | 入选。加载和执行需要同时兼容 checkpoint 专有布局、归一化及 QKV 限制，不只是模型白名单。与原 DBRX 发布去重为不同事件。 |
| [llama.cpp #6591](https://api.github.com/repos/ggml-org/llama.cpp/pulls/6591) | `2024-04-12T10:45:06Z` | 北京时间 04-12，窗外；改量化分片元数据的事件不转移日期。 |
| [llama.cpp #6616](https://api.github.com/repos/ggml-org/llama.cpp/pulls/6616) | `2024-04-12T01:44:51Z` | 北京时间 04-12，窗外；它改 grammar sampling 路径，不并到 #6555 的 schema 转译合入与作者示范中。 |
| [llama.cpp #6637](https://api.github.com/repos/ggml-org/llama.cpp/pulls/6637) | `2024-04-12T11:49:22Z` | 北京时间 04-12，窗外；KV cache 满时的日志改动不是本日调度变化。 |
| [Google Research：Contrastive neural audio separation](https://research.google/blog/contrastive-neural-audio-separation/) | 官方文章 04-12 | 原文讨论端侧双麦克风信号分离；即使相邻日期时区不明，它也未提供基础模型的跨模态表示或生成机制，不再为排除项补造时刻。 |
| Seed ID 215：[HQ-Edit](https://arxiv.org/abs/2404.09990) | 目录 `PublishDate=1713110400000`，显示为 04-15 北京；arXiv v1 也在 04-15 才提交 | 两条证据都不能放入 04-13；目录字段不叫论文首公开，也不拿后来的正式发表追记本窗。相邻另一篇 Seed ID 74（Magic-Boost）的 `1712592000000` 归 04-09 目录日期。 |
| [Introducing OpenAI Japan](https://openai.com/index/introducing-openai-japan/) | 官方页面与 RSS 日期层均为 04-14 | 上线日与本窗不同，日报不前移，也不从日语定制发布的速度宣传推断底层机制。 |
| [GLM-4-32B-0414](https://github.com/zai-org/GLM-4#project-updates) | 发布说明写 2025/04/14 | 名称后缀不是 2024 日期，排除跨年误命中。 |

候选冻结范围：2 个具名合入家族，均静态审阅，未自验吞吐或复现。合入、仓库原件与日报本文足以复核，不需要访问临时工作区。保留项与恢复条件见 [日报 §5](../../14/README.md#5-缺口与下一步)。
