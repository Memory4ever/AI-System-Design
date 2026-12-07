# 2024-04-22 Daily：原始发现与停点

窗口是北京时间 2024-04-21 自然日。2026-12-03 12:13～12:17（UTC+08:00）定点检查；只看模型、训练、推理、平台、Agent 与多模态机制。在官方日档、实际返页停止点或具名事件原件停止。未扫描每周源，未使用 Catchup，未访问暂停的混元与指定 OpenReview 路径及等价入口。

## arXiv 公告边界

按 [美东公告时刻表](https://info.arxiv.org/help/availability.html#announcement-schedule)：常规美东周四 04-18 20:00 EDT 对应北京周五 04-19 08:00，下一批美东周日 04-21 20:00 EDT 对应北京周一 04-22 08:00。没有北京 04-21 的常规公告批；这不是各篇的精确公开时刻。通过恢复的 `find-board.rb` 按公告日读取官方 CS 原榜捕获，仅核榜头与三分组全量计数边界，未把相邻日宽榜送入初筛。

| 原榜捕获 | 公告日 | 新稿／跨列／修订 | 捕获原件 SHA-256 |
| --- | --- | --- | --- |
| [20240419044123](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new) | 2024-04-19 | 345／30／230 | `f6791f45dcb5d89afb29b9d2fdc8cf508e158c0879abe35f561befdeef73a8c6` |
| [20240423004749](https://web.archive.org/web/20240423004749id_/https://arxiv.org/list/cs/new) | 2024-04-22 | 313／29／218 | `347374749f9e6f357fcb4a6b9f8b0d91f01873efe648d7d530cb3c93fbe1fcbc` |

唯一额外 arXiv 定点是机构目录命中的 Hyper-SD：[精确 v1](https://arxiv.org/abs/2404.13686v1)为 04-21 15:16:05 UTC **提交**，是美东周日 11:16:05；落在美东周一公告组，对应北京 04-23。[Tue 回收原榜新稿第 299 条](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new#item299)确认该 ID；其捕获哈希为 `7d583541ee5e903a57e9ec44fb7472cc4dd1fac8251047cb9cb2161e0bb5c16a`，[DataCite `registered`](https://api.datacite.org/dois/10.48550/arXiv.2404.13686)为 04-23T02:30:10Z，后者只是登记字段。精确 ID 只作日期核验，不推迟或提前已有候选。

## 机构切片与 Seed 分页

- 检查可复用原始切片 `scope-*`。统一查 ISO 日期、英文日期和中文日期；有时间字段时转 UTC+08:00。OpenAI RSS 检查 04-17～04-24 `pubDate`，目标日无条目；两侧有 [Instruction Hierarchy](https://openai.com/index/the-instruction-hierarchy)（北京时间 04-20）与 [API 客户功能](https://openai.com/index/more-enterprise-grade-features-for-api-customers/)（RSS 北京 04-23）。Anthropic Alignment 索引与 Circuits 原件停于 04-26 的相关具名线索；同月机构记录的可见性不外推为全站召回。
- DeepMind 原始目录 p8/p9 停在 2024 年 4 月的 [助手研究](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/)（原页 04-19）；Google Research 四月档 04-19 Gboard、04-23 修复构建之间无 04-21 卡片。Meta AI p8 直接具名的模型发布为 04-18 Llama 3，同页下一相关日期是 04-25。Qwen p8 的 04-16 CodeQwen 与 p7 的 04-25 110B 夹住本窗。不把当日讨论当作这些机构的独立发布。
- DeepSeek 现行更新日志和 VL/V2、Kimi 博客（可见最早 05-29）及作者组织、智谱 Research/官方 GLM 仓与发布记录、ERNIE 博客和官方项目、MiniMax 中英文站和 Agent 站，只对本窗的相关机制做目录和具名补检。官方域名搜索用 `April 21, 2024` 加模型／推理／研究，停在返回的具名线索；现代目录或有限搜索没有补齐历史缺口。MiniMax abab6.5 原件为 04-17；MiMo 源起于 2025 年，而非当日检索故障。

Seed 官方 [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 和 [博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)的 2024 切片，读实际 `sub_article_list` 而非 `total`。论文 token 0/20/40 实返 19/18/10（声明 52），博客 token 0/20 实返 2/0（声明 31）；各止于 `has_more=false` 且 `next_page_token` 为空。49 个实返条目的 `ArticleMeta.PublishDate` 毫秒值转为 +08:00 后，唯一窗内目录条目为论文末页 `ArticleID=152`，`1713628800000` 对应 04-21 00:00+08:00，字段不等于正文公开。其原件指向 `2404.13686`。

## 事件原件与代表性处置

| 原始材料 | 日期、贡献边界与处置 |
| --- | --- |
| [llama.cpp Metal #6777](https://github.com/ggml-org/llama.cpp/discussions/6777) | 首帖 `2024-04-20T02:23:50Z`；维护者回答 `2024-04-21T12:42:54Z`，明确指出派发，并链接当日 `committer.date=2024-04-21T12:35:40Z` 的[精确代码](https://github.com/ggml-org/llama.cpp/commit/e8d35f47cb8cb4002fca02e18aaa1cb9fa21d6f1)。以新增机制解释入选；不会从内联的已禁用阈值生成配置建议。 |
| [llama.cpp #5021](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5021)及[系列评论](https://api.github.com/repos/ggml-org/llama.cpp/issues/5021/comments?per_page=100&page=2) | 聚合 PR 首开 `2024-01-18T17:06:57Z`、合入 `2024-04-30T09:16:09Z`，两者都非本日。04-20T19:31:07Z 评论在北京 04-21 仅转贴邻日 4096/128 分离测试，不当成新实验。命令与本窗双臂观测分别是 04-21T08:59:58Z 与 04-21T13:15:27Z（均北京时间 04-21），[f16 mask 跨后端警告](https://github.com/ggml-org/llama.cpp/pull/5021#issuecomment-2068076864)是 04-21T15:04:49Z。采新对照，区分警告与解决；[AMD #6773](https://github.com/ggml-org/llama.cpp/pull/6773)未合入，后续聚合 diff 不能绑定实验。 |
| [TGI #1781](https://api.github.com/repos/huggingface/text-generation-inference/issues/1781) | 04-21T05:51:44Z 首帖述 TGI 1.3 使用 Llama 3 不在 EOS 停止，作者猜测 tokenizer 或 prompt template。另一个[用户回帖](https://github.com/huggingface/text-generation-inference/issues/1781#issuecomment-2067924002)的模型修订号和特殊 token 警告不能补作首帖环境。没有同一部署的 tokenizer、template、EOS 配置及实际 token 流的受控对比，也无当天已确认修复；记兼容症状，不评分、不宣告根因或影响所有 TGI 1.3 部署。 |
| [AgentKit `0.1.4`](https://pypi.org/pypi/agentkit-llm/0.1.4/json) | sdist 上传 04-21T03:10:19.725877Z，SHA-256 `1dbb7a5eb6e46713ec821bcb027b4782db6c33206fe662a161a1a0ceba5afb7d`；与 [0.1.3.post1](https://pypi.org/pypi/agentkit-llm/0.1.3.post1/json) SHA-256 `e667c9f4bd20a489f88ab1c48a11ed77f0e01479daeb3a0570bdf2de3275fa45` 做归档全文件差分。运行代码仅 `llm_api/GPT.py`、`llm_api/claude.py` 变为优先从环境加载 provider 凭据、否则读取既有文件；`setup.py` 另加 `all` 依赖组，伴文档与元数据变化。未改图、调度和轨迹机制；该版本执行增量不入选，不重复计入[报告日 04-19 的论文](../../19/README.md#4-证据与知识整合)。 |
| [Hyper-SD artifact 与用法](https://huggingface.co/ByteDance/Hyper-SD/commits/main) | [作者新闻](https://huggingface.co/ByteDance/Hyper-SD#news)记 04-20 checkpoints/演示公开、04-21 ControlNet 用法、04-23 技术报告。早期 `bc77397`（04-21T08:53:08Z）只删除指向不同家族 [LCM](https://arxiv.org/abs/2310.04378) 的错误链接；本窗末版 [`3d6b043`](https://huggingface.co/ByteDance/Hyper-SD/blob/3d6b043be015a858601b281526b1fe8ca7636710/README.md)（04-21T15:42:18Z）相较该版增加既有 LoRA、调度器和 ControlNet 示例，不含成对结果、独立训练算法事件或论文正文。[项目页同时代差分 `64d4775`](https://github.com/Hyper-SD/Hyper-SD.github.io/commit/64d477507e0010e0233c5e73170a2a97c6fa798c)已有项目摘要及示例图，变化是既有模型和 demo 链接；不把摘要和示例当全稿，亦不采用源文件当时的错误 BibTeX ID。不能从 Git/HF 提交字段单独证明部署或可见性时刻。 |

TGI、AgentKit 与 Hyper-SD 的限界已落到原件；仅保留两项不同技术证据（Metal 派发、ROCm attention 双臂资源对照），没有 Books 写入。历史缺口与定点恢复见 [日报 §5](../../22/README.md#5-缺口与下一步)。
