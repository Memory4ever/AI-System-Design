# 来源侧记 — 2024-10-19 Daily

北京时间 2024-10-18，UTC 10-17T16:00:00Z 至 10-18T16:00:00Z。不用 Catchup，保持用户停止的整源及已识别身份。作者声明、Git 对象时钟、公开事件和目录各有证据角色。

## 已确认的机构事件

- [OpenAI RSS](https://openai.com/news/rss.xml) 有 2024 年 170 项，17 日的 o1 说明是 10-17T00:00:00Z，处在本窗前。[API history](https://developers.openai.com/api/docs/changelog) 与 [Realtime 发布更新](https://openai.com/index/introducing-the-realtime-api/) 的 10-17 日期标签没有时区。[作者论坛](https://community.openai.com/t/audio-support-in-the-chat-completions-api/983234.json) 的 topic / 管理员首帖 18:41:20.444Z / .511Z 同属北京时间 10-18。取普通请求音频的交付，本地日 [10-03](../../03/README.md#4-证据与知识整合) 已复核早期 Realtime。
- DeepSeek [Janus v1](https://arxiv.org/html/2410.13848v1) 在实际原榜 N558。[Git 初始 README](https://raw.githubusercontent.com/deepseek-ai/Janus/659982f4139dae31d92148360dba38c0bbd7999e/README.md) 对象记录 11:58:52+08；[HF 史](https://huggingface.co/api/models/deepseek-ai/Janus-1.3B/commits/main) 初对象 247e00a… 04:19:26Z 与 08b9a5d… 05:23:43Z 同日；15 小时样本还有普通仓观看和问题活动。只用这些字段作确切原件同族、当日可见范围，不推最早时分。固定 v1 不吸收当前 Janus-Pro 等资产。V2.5 工件 8 个，跨 10-08→12-11，未见本日相关变化。
- Google [Vertex 具日表](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_18_2024) 的 managed 405B GA 为部署状态，作者只有日期。它不提供独立性能、配额、模型机制或具体生效时分。
- [H2O.ai 公告](https://h2o.ai/company/press-media/2024/h2o-ai-launches-new-multimodal-foundation-models/) 顶部 10-16、正文 10-17 07:00 PT。按正文明示时间是北京时间 10-17 22:00。[2B 工件史](https://huggingface.co/api/models/h2oai/h2ovl-mississippi-2b/commits/main) 首对象 4e6fc5aa7 10-17T05:57:28Z，[800M](https://huggingface.co/api/models/h2oai/h2ovl-mississippi-800m/commits/main) 62d81c6e9 06:00:18Z。N442 采用独立首次完整技术稿证据，不重发原权重。2B 10-18T13:32:55Z 的 01c53100d 只纠正型号名，16:41:50Z 另一次样例 typo 落下一北京日。

## Meta FAIR 汇总身份

[FAIR 10-18 原文](https://ai.meta.com/blog/fair-news-segment-anything-2-1-meta-spirit-lm-layer-skip-salsa-lingua/)只见官方日标。公共事件按 MovieGenBench [14 时 UTC](https://data.gharchive.org/2024-10-18-14.json.gz)、[15 时 UTC](https://data.gharchive.org/2024-10-18-15.json.gz)、[22 时](https://data.gharchive.org/2024-10-18-22.json.gz)、[23 时](https://data.gharchive.org/2024-10-18-23.json.gz) 四小时精确 repo 过滤。末两小时在后窗。没有借这些样本断言其他时间没有事件。

| 家族 | 原件日期证据 | 处置 |
| --- | --- | --- |
| MovieGenBench | [公开 PushEvent](https://data.gharchive.org/2024-10-18-14.json.gz) id `42986459417`、`public=true`、10-18T14:31:34Z，主线 `760bfa3…`→[005d3d6](https://github.com/facebookresearch/MovieGenBench/commit/005d3d6ee2bc460e548c426fe697aef7465ea003)。旧 PR #1/#2 所见 [b070de3 树](https://api.github.com/repos/facebookresearch/MovieGenBench/git/trees/b070de3e644c56f82f2587ff968ab81b16f46531?recursive=1) 仅无标签视频清单。根对象早于公开事件，已见两个 JSONL blob 同于当前公开树。 | 固定 [SFX 文件](https://github.com/facebookresearch/MovieGenBench/blob/005d3d6ee2bc460e548c426fe697aef7465ea003/benchmark/MovieGenAudioBenchSfx.jsonl) 与 [SFX+Music 文件](https://github.com/facebookresearch/MovieGenBench/blob/005d3d6ee2bc460e548c426fe697aef7465ea003/benchmark/MovieGenAudioBenchSfxMusic.jsonl) 各 527 ID，Git blob 核同 `8d0854f6b98d631b0126fb379f98a17ae362af8b` 和 `0620d2b3f18d87626ab627878f4502255adc1602`，同 ID 的视频 prompt 527/527 相同，音频 prompt 0/527 相同。旧论文用同家族，公开媒体/模型效果未核。 |
| Lingua | [575fb6e 初始树](https://github.com/facebookresearch/lingua/commit/575fb6eb378e29b87909516072d36c26e8d3c618) authored/committer 10-18T15:45:22Z、仓库 createdAt 10-16T19:16:50Z，PublicEvent 15:31:01Z（无 tree），Watch 15:35:00Z。#1 打开 22:21:33Z，#2 打开 23 小时，在下一北京日。 | 初始树实际 checkpoint.py、distributed.py、data.py 的训练状态/布局/预取责任，未执行训练和恢复。 |
| Spirit LM | [v1](https://arxiv.org/html/2402.05755v1) 2 月；[模型卡](https://github.com/facebookresearch/spiritlm/blob/main/MODEL_CARD.md) 10-18 工件，公开仓 15:58:40Z 有可见活动。[v2](https://arxiv.org/abs/2402.05755v2) 提交 19:18:41Z，属于下一北京日及以后可能公告。9 月 #1 的原创建/合入对象没有当时可见性证明。 | Expressive 的 style tokenizer 与原论文实行不同生产者。模型工件请求遇 401 停。 |
| LayerSkip | [#8](https://github.com/facebookresearch/LayerSkip/pull/8) createdTime 10-17T21:07:01Z、mergedTime 21:25:39Z，六提交 [squash 2f8a4ed](https://github.com/facebookresearch/LayerSkip/commit/2f8a4edad45ab5856b8148a00d229bfd864a45f2) 实改两个文件，10-20T02:59:09Z 是后续引用；[权重集合](https://huggingface.co/collections/facebook/layerskip-666b25c50c8ae90e1965727a) 可读，指定权重 API 401。R726 v2→3 规范化正文相同。 | 只采已合入兼容性和其作者证据，权重权限止于明确入口。 |
| SAM 2.1 | [官方 README](https://github.com/facebookresearch/sam2#latest-updates) 明示 09-30 已发布开发套件和权重。[HF 历史](https://huggingface.co/api/models/facebook/sam2.1-hiera-large/commits/main) 另有 09-24 对象。 | 博客重复早期发布，不把后来加入的发布渠道和 pipeline 归为本窗。 |
| MEXMA | [原 v1](https://arxiv.org/abs/2409.12737v1) 9 月， [原模型提交](https://huggingface.co/facebook/MEXMA/commit/99eafa61c9) 10-07T09:05:53Z，[作者仓](https://github.com/facebookresearch/mexma) 有 09-11 对象记录。 | token 和语句监督同核。汇总未提供有设计变化的后续工件，旧对象不单独证明更早公开。 |
| Self-Taught Evaluator | [v1](https://arxiv.org/html/2408.02666v1) 8 月；[RAM 入口](https://github.com/facebookresearch/RAM/tree/main/projects/self_taught_evaluator)、[DPO data 元数据](https://huggingface.co/api/datasets/facebook/Self-taught-evaluator-DPO-data)可读，库创建 09-26，模型 API 返回 401。 | 未认定新的训练机制。若同一模型的同期公开版清单和旧稿差分可读，再核实是否首次具备独立工件作用。 |
| SALSA、OMat24 | 只按作者博客定位身份。 | 前者的进攻能力资料不展开，后者属暂缓 AI for Science。 |

## 其余登记来源和结束位置

- Anthropic 当前 [Research](https://www.anthropic.com/research) 及新闻，所见最近可读 [10-08 新闻快照](https://web.archive.org/web/20241008204154id_/https://www.anthropic.com/news)，API 具名邻项 10-08→10-22。已知 0.36.1 SDK 归北京时间 10-16。目标日 Research/News 原档未复原。
- Google Research 年筛有 730 目录条目计数，不是当日条目数。DeepMind p4 的具名 10-14、10-09 与全年目录只能补有限范围。已明确挑战的原身份仍停止。
- Meta Publications 近邻归档仅还 2026-10-06。Qwen 09-19→11-12 的 blog p5/p6 和已追 72B 工件不能推其它原研究站。Kimi 已读具日变更 09-30→11-04，窗口没有该载体记录。
- Z.ai 首 1/2 页现代研究索引及当前发布表，近邻归档 2026-06-28。两个现有项目开/合 PR 以 2024-10-17..18 粗检索再转北京时间，合入结果皆空。打开唯一 [CogVideo #432](https://github.com/zai-org/CogVideo/pull/432) 为 10-18T17:13:47Z，实际下一北京日，[patch](https://github.com/zai-org/CogVideo/pull/432.patch) 只三个语言 README、换行及社区链接，10-28 才合入。
- Seed US locale 原列表论文三页 19/18/10 后 stop，声明 52；博客 2/0 后 stop，声明 31。原元数据最新相邻日期换算北京时间 10-10/10-22。更大 token 仍空不提升覆盖。
- 百度千帆表 2024 年实际邻 10-11/10-29。当前页的 10-18 是 2026。历史 ERNIE develop 无当窗提交，不表示历史机构目录覆盖，归档最近 2025-06-30。
- MiniMax 双语 API p8→p9→p10 各 6/5/0，p9 已末；中文最末 2024-10-23T09:11:47.380Z、英文 2025-02-09T16:00Z。最近归档 2025-05-14。其它当前页面无本日确件。
- MiMo 是 2025 年后设研究来源，[首稿](https://arxiv.org/abs/2505.07608v1)在目标窗之后；其它小米主体仍各自按实际来源。混元继续整体停止。

有可读同期机构日档、对应原件及可复算公开时间、或获明确允许之后的同身份材料，才触发定点重开。
