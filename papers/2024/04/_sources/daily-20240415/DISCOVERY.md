# 2024-04-15 Daily：原始发现与停点

- 目标公开日：北京时间 2024-04-14（周日）。定点检查 2026-12-03 11:35 起（UTC+08:00）；从有日期的可复查原件重建本日，不继承邻日报告的候选结论。
- 限每日来源、当窗主题与具名触发。未执行 Weekly、未使用 Catchup、未查 AI for Science、未访问暂停的混元与指定 OpenReview 路径及等价入口。

## arXiv 周末公告边界

[官方公告时刻表](https://info.arxiv.org/help/availability.html#announcement-schedule)使用美东时间。前一常规公告是周四 04-11 20:00 EDT（北京 04-12 08:00），下一常规公告是周日 04-14 20:00 EDT（北京 **04-15 08:00**），两者之间无北京 04-14 常规批。这里的时刻是排程换算，不是逐篇发布时间。

以恢复原件 `find-board.rb 2024-04-12` 与 `find-board.rb 2024-04-15` 定位，实际停止于榜头、完整分页计数和三栏交界：

| 官方原榜捕获 | 榜头 | 新稿 / 跨列 / 修订 | 捕获原件 SHA-256 |
| --- | --- | --- | --- |
| [20240412193638](https://web.archive.org/web/20240412193638id_/https://arxiv.org/list/cs/new) | Fri, 12 Apr 24 | 334 / 54 / 233 | `e8b9c7223a13d406ae7d752dcf543d93143a0a08de572e71d043c8921cbd1fc1` |
| [20240415045515](https://web.archive.org/web/20240415045515id_/https://arxiv.org/list/cs/new) | Mon, 15 Apr 24 | 276 / 34 / 224 | `60154b6d2f94f1448cb9f053691867409db88747c92f95ad13cc29d84d81bfe3` |

12 个合同 CS 分类共享此常规边界，无须把两个邻日的宽榜扩成待审题摘队列。补检遇到 Inheritune 的第三方日期为 04-14，定点回到 [Mon 04-15 新稿 #271](https://web.archive.org/web/20240415045515id_/https://arxiv.org/list/cs/new#item271)的 ID `2404.08634`，不拿 04-12 v1 提交日或第三方日期替代北京公开日。

## 每日机构切片

在可用归档中过滤北京 04-14、名义日期 `2024-04-14` / `April 14, 2024` / `2024年4月14日`，并用邻接日期给列表定界。辅助检索只读首次返回的相关线索，主题限定模型、训练、推理、Agent 与多模态系统；到精确原件、邻接窗口或实返分页停止，不以搜索计数填日档。下表不宣称全机构无其他发布。

| 入口 | 实查范围与停止位置 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/)与 [RSS](https://openai.com/news/rss.xml)的 `item/pubDate` 取北京时间 04-11～04-18，唯一日期命中为 [OpenAI Japan](https://openai.com/index/introducing-openai-japan/)的 `Sun, 14 Apr 2024 00:00:00 GMT`；[日文原页](https://openai.com/ja-JP/index/introducing-openai-japan/)同标 04-14。RSS 整点用于归日，不冒充实际发布时刻。定点查 [API Changelog 四月段](https://developers.openai.com/api/docs/changelog)的 04-09 GPT‑4 Turbo with Vision 与 04-15 Batch API；均非本窗。 |
| Anthropic | [Research](https://www.anthropic.com/research)与 [Alignment 新闻存档](https://www.anthropic.com/news?subjects=alignment)，对站内当日与 Claude/训练/可靠性作有界补检；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024)正文为 04-26，未见当日具名技术稿。 |
| Google | [DeepMind News p9](https://deepmind.google/blog/page/9/)查 [SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/)（03-13）到 [AI 助手研究](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/)（04-19）；[Google Research 四月档](https://research.google/blog/2024/04/)可见 04-12／04-16 相邻卡片，[出版目录](https://research.google/pubs/)只作有界主题补检。 |
| Meta / FAIR | [Research](https://ai.meta.com/research/)及 [Blog p8 历史块](https://ai.meta.com/blog/?page=8)的 [OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/)（04-11）和 Llama 2/Mathpresso（04-15）相邻卡；属域搜索发现另有两个 04-14 语音研究卡，已回查各自原稿（下表）。 |
| Qwen | [Blog p8](https://qwenlm.github.io/blog/page/8/)实读相邻段：04-02 Qwen1.5-32B 后是 04-16 CodeQwen1.5。当天主题补检未取得具体的新公开稿，不把发布记录夹核泛化到模型仓全部提交。 |
| DeepSeek | [官网](https://www.deepseek.com/)与 [API 更新日志](https://api-docs.deepseek.com/updates/)，以 [VL](https://github.com/deepseek-ai/DeepSeek-VL)及 [V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)原件定界；未恢复此日官方技术档。 |
| Moonshot | [Kimi 平台旧端](https://platform.kimi.com/blog)到 2024-05-29，再查 [官方仓组织](https://github.com/MoonshotAI)的早期长上下文与 API 具名线索；无覆盖 04-14 的官方日档。 |
| 混元 | 暂停，未访问。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)现行目录与[发布说明](https://docs.z.ai/release-notes/new-released)，以 [GLM-4](https://github.com/zai-org/GLM-4)、[CogView3](https://arxiv.org/abs/2403.05121)作具名锚；当日目录未恢复。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)与官方 2024 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)／[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)世代；原始响应的 `sub_article_list`：论文 token 0/20/40 返 19/18/10（`total=52`），博客 0/20 返 2/0（`total=31`）；均停于 `has_more=false`、`next_page_token` 为空。`ArticleMeta.PublishDate` 毫秒转 +08:00，49 条实返项无当日。论文末页 [HQ-Edit `ArticleID=215`](https://arxiv.org/abs/2404.09990) 的目录 `1713110400000` 对应北京时间 04-15 00:00；这只是目录字段，不取代首公开原榜或补足差额。 |
| ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓](https://github.com/PaddlePaddle/ERNIE)、[季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)定点查文心模型技术事件；当日档未获得。 |
| MiMo | [官方站](https://mimo.xiaomi.com/)、[首代仓](https://github.com/XiaomiMiMo/MiMo)与 2025-05 [作者报告](https://arxiv.org/abs/2505.07608)表明本窗早于该来源。 |
| MiniMax | [英文站](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[官方仓组织](https://github.com/MiniMax-AI)与 [Agent 技术博客](https://agent.minimax.io/docs/techblog)定点定位 [abab6.5](https://www.minimax.io/news/abab65-series)（04-17），未得本日原始官方目录。 |

## 工程触发、工件与代表性处置

从官方域名限定 `Apr 14, 2024` 与 `FlashAttention / hipBLAS / grammar / JAX Metal`，只复读具名 PR 和兼容性 issue；GitHub commit 主题切片尝试受限流，继续走精确网页、事件字段、作者 fork 与 patch，不把整个 GitHub 视为每日来源。Idefics2 补检只由日期线索触发，不扩扫 Hugging Face。

| 原始材料 | 判定依据与边界 |
| --- | --- |
| [OpenAI Japan](https://openai.com/index/introducing-openai-japan/) | 本窗。办公室本身非研究；厂商披露日语定制的 GPT‑4 和将来扩展 API，声称优于 GPT‑4 Turbo、最高 3 倍更快；没有可核的架构、tokenizer、训练/推理差异、工作负载/硬件/精度或延迟与吞吐口径。无法从产品发布推得新的模型系统选择；范围相关部分也不入选、不使用其速度数值。 |
| Meta [CoLLD](https://ai.meta.com/research/publications/colld-contrastive-layer-to-layer-distillation-for-compressing-multilingual-pre-trained-speech-encoders/) 与 [Multi-task TTS](https://ai.meta.com/research/publications/multi-task-learning-for-front-end-text-processing-in-tts/) | 两卡标 04-14，却分别已有 [2309.07707](https://arxiv.org/abs/2309.07707) 与 [2401.06321](https://arxiv.org/abs/2401.06321v1)；arXiv DOI 的 DataCite `registered` 分别 `2023-09-15T01:28:15.000Z`、`2024-01-15T02:32:06.000Z`，证明同一原稿早于本窗（不是把注册时刻当论文公开时刻）。研究卡是早稿资料或会议日期映射，所见核心摘要未宣告本窗独立修订；不从机构卡片日期重记。 |
| [llama.cpp #6646](https://github.com/ggml-org/llama.cpp/pull/6646) | `createdTime=2024-04-12T22:54:33Z`，北京 04-13；[作者 04-13T20:08:38Z 评论](https://github.com/ggml-org/llama.cpp/pull/6646#issuecomment-2053746243)属北京 04-14，描述间歇错误输出的竞态并请对方确认，不提供可绑定精确版本的前后结果。当前[修复 patch `359d0f…`](https://github.com/ggml-org/llama.cpp/commit/359d0f565e63b1d1527e18919d68e23e83a9c1aa.patch)在 `flash_attn_vec_ext_f16` 循环中 `V_k*KQ2` 消费后加 block barrier；其 `authoredDate=2024-04-13T22:05:43+02:00`，但 `committedDate=2024-04-17T20:31:46+02:00`、`pushedDate=null`，PR 时间线另记录 04-17 将旧头 `7999f787c4df2cfb0495dbe6f9514fcda07b21b9` 重写成 `44ca5764…`；旧头的精确 commit/patch 在项目和作者 fork 请求均为 404。04-14T09:22:38Z CI 评论被编辑，现行正文写 `44ca5764…` 且图表起点 `1713379977` 是 04-17T18:52:57Z；不能从评论首创建时间倒填证据。最终 `mergedTime=2024-04-18T11:15:32Z` 指向实验分支，不当作本窗或主干发布。早期何种修复可公开复查尚不能定界，见 §5。 |
| [llama.cpp #6670](https://github.com/ggml-org/llama.cpp/issues/6670) | `createdAt=2024-04-14T00:26:27Z`。报告者在 RX 6900 XT、ROCm 6.0.2、量化 Mixtral 下对照去掉 hipBLAS 的重建，描述随 prompt 长度改变的错误输出；没有算子 trace 来归因。维护贡献者 `2024-04-14T09:02:50Z` 在 RX 6800／另一 ROCm 配置未复现，另一次用户跟帖 `2024-04-14T21:07:31Z` 已属北京 04-15。保留报告和反例，不把可疑关联升格为 GPU/ROCm 缺陷机制、版本修复或基准。在本窗没有可验证的新设计约束，不入选。 |
| [llama.cpp #5599](https://github.com/ggml-org/llama.cpp/issues/5599) | BNF 约束旧帖二月，04-14 只有机器人标 stale，未改变语法解码行为或提供新的失败证据。 |
| [jax-metal #20750](https://github.com/jax-ml/jax/issues/20750) | 网页表面显示 Apr 14，但 `createdAt=2024-04-14T17:08:12Z`，北京 04-15 01:08。排除日期，不把第三方用户报告当作 JAX 更新。 |
| [Idefics2 的 `3392312` 工件](https://huggingface.co/HuggingFaceM4/idefics2-8b/commit/3392312bb6134cef532fa72f57e27e9f9296a231) | [作者 Hub API](https://huggingface.co/api/models/HuggingFaceM4/idefics2-8b/commits/main)给 Git 日期 `2024-04-13T18:30:03Z`，归北京 04-14。父版本 [036a316](https://huggingface.co/api/models/HuggingFaceM4/idefics2-8b/tree/036a31642cb3120cff4bef33f3e3687929309b96?recursive=true)对照 [3392312 工件树](https://huggingface.co/api/models/HuggingFaceM4/idefics2-8b/tree/3392312bb6134cef532fa72f57e27e9f9296a231?recursive=true)，仅 `generation_config.json` 变动：禁采样 32000/32001 两个视觉占位 token，并让回合结束 32002 与文本 EOS 2 同属停止条件；权重七分片、index、预处理与 tokenizer 均无变化。北京 04-15 的 [bc364a7](https://huggingface.co/HuggingFaceM4/idefics2-8b/raw/bc364a7fd1b614dd136ec0d40aa34a0806652f8d/generation_config.json)恢复 EOS 单值 2、保留禁采样；其工件树变动也含 shard #1 和 index，不能把这一上传当作 04-14 公开。作者[公开介绍](https://huggingface.co/blog/idefics2)标 04-15；未恢复能证明 `3392312` 当日开放的公告、快照或可见性事件，故只作可重开线索。没有验证选定生成配置在实际 runtime 的加载结果。 |

日级主题筛选和具名线索定界完成，0 个可确认候选；无 Books 修改。外部材料的精确恢复条件和独立验收见日报 [§5](../../15/README.md#5-缺口与下一步) 与 [§6](../../15/README.md#6-复核)。
