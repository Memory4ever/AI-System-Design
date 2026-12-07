# 2024-01-16 Daily｜发现与首批准入

接力 `ASD-DAILY-2024-0102-RELAY`；本日窗口北京时间 2024-01-15。

## 原榜与筛选范围

共享 CDX 只给定位。[20240115050223 原样重放](https://web.archive.org/web/20240115050223id_/https://arxiv.org/list/cs/new) 实盘 SHA-256 `c73a112fe98b85f5ed58bdae819f4f648efb417367876134e16ec5e89527fa13`。三个段头均为 Mon, 15 Jan 24，New 1–260、Cross 261–306、Replace 307–466，单页 466 个唯一 ID、无下一页。源日前一日的正常 ET 星期日批次不受 01-15 ET 延期影响。非 Catchup。按模型、训练、推理、VLM、Agent 工具、检索与系统证据主题扫标题，再读有关摘要；不把 466 变成逐篇审阅队列。替换项必须核精确版本、时间和正文差分。

续跑从 `/private/tmp/asd240102-boards/20240115-20240115050223.html` 按每个 `dt` 的身份复算，非摘要交叉引用计数：New 260（`2401.06133` 到 `2401.06769`）、Cross 46（`2401.06132` 到 `2401.06755`）、Replace 160（`1404.4599` 到 `2401.06102`）。页首总数与 466 条明细相符、低于 2,000 条显示上限，HTML 完整结束。源日抓取为北京 01-15 13:02:23；同目录四个 `20240116-*` 实盘（北京 01-16 10:02、11:20、11:53、13:57）均还显示同一 Mon, 15 Jan 24 榜及相同首末条、栏数。它们不是新日公告。按[同期官方日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)的 ET 01-15 假期解释为什么可能仍有旧榜，不能因规则断言单篇或全日归属。

## 首批准入与排除

**当前最先待独立准入（未签）：** 按本表前九项原序对照报告 §3 #1–9 与原榜，检查公开窗口、主题停止范围、准入和评分；随后用 N15/N60 核两种常规排除，用 C265/C266/C278、N92/R461 核范围与安全排除，用 R420/R451/R466 核本页「差分续核」的三类修订处置。初判栏保留当时的问题，不能覆盖下方已实取的差分。按[报告 §5](../../16/README.md#5-缺口与下一步)转入后续独立证据；若发现共同误判，只重开对应集合。

| 材料 | 初判 | 判断与接下来要验的事实 |
| --- | --- | --- |
| [N255 APAR](https://arxiv.org/abs/2401.06761v1) | 拟入选，深入 | 单线解码的顺序依赖 → 指令训练让模型标出结构化分支，由 runtime 并发消费 → 要比较序列步数、总 token、KV 和并发下时延；不能把适用分支的加速当无条件解码收益。 |
| [N37 MMVP / Eyes Wide Shut](https://arxiv.org/abs/2401.06209v1) | 拟入选，深入 | 文图对齐可把不同视觉图案映射得过于相近；按反例对与换表示验证失败路径。选题构造不能估计自然分布视觉错误率，需分开基准与 MoF 干预。 |
| [N33 EASYTOOL](https://arxiv.org/abs/2401.06201v1) | 拟入选，标准 | 长原文档不等于可消费工具契约；显式精简、统一说明，比较调用质量及上下文预算。要检查 token 账是否含转换、信息删除与接口歧义。 |
| [N103 ToolGen](https://arxiv.org/abs/2401.06391v1) | 拟入选，标准 | 内部文本预测没有仓库符号表；让模型选择何时使用普通代码补全，使正确依赖可由外部工具提供。只评正常代码正确性、编译或测试，不做漏洞生成。 |
| [N118 Mission: Impossible Language Models](https://arxiv.org/abs/2401.06416v1) | 拟入选，深入 | 比较同源文本控制与系统置换的训练轨迹，检验“可能与不可能语言一样易学”的假设；需要分离语法归纳偏好和信息破坏导致的熵差。 |
| [N123 HetLoRA](https://arxiv.org/abs/2401.06432v1) | 拟入选，深入 | 端侧异构预算下共享 rank 可能拖慢慢客户或浪费快客户；异构 rank、自裁剪与服务端聚合共同改变传输和收敛，不能由不集中原数据推断正式隐私保证。 |
| [N187 Prometheus-Vision](https://arxiv.org/abs/2401.06591v1) | 拟入选，标准 | 仅文本 rubric judge 无法判断图像落地；让评审器同时消费图和用户评分条件。人评校准与教师同分必须分开。 |
| [N230 标注预算的 SFT 实验设计](https://arxiv.org/abs/2401.06692v1) | 拟入选，标准 | 用 diversity / uncertainty 选择待标注指令，区分预算与数据抽样；要验不同任务、标注费用定义和选择开销。 |
| [N247 不确定性与用户依赖](https://arxiv.org/abs/2401.06730v1) | 拟入选，深入 | 回答语气、回答正确性与人类采纳不是同一指标；受控人评和偏好数据证据检验表达不确定是否足以改变人行为。 |
| [N15 模拟口试](https://arxiv.org/abs/2401.06160v1) | 排除：领域应用 | 小组口试原型和教学反馈没提供可改变通用 Agent 执行或基础模型选择的对照。 |
| [N60 扩散综述](https://arxiv.org/abs/2401.06281v1) | 排除：未见新增命题 | 摘要明确为变分/图模型教学性重述。核其宣称补充的推导是否有独立新结论后关闭，不因扩散主线关键词准入。 |
| C265/C266/C278、N92/R461 | 排除：阶段或安全边界 | 不展开生物设计和攻击内容；只留原榜序号供独立核验。 |
| R420 / R451 / R466 | 需要精确差分 | 分别是扩散 block cache、仅可作防御聚合的安全信号、表征读出；重列不能替代实质性判断。 |

机构已核 [OpenAI RSS](https://openai.com/news/rss.xml) 01-15 08:00 GMT 的 [elections 官方页](https://openai.com/index/how-openai-is-approaching-2024-worldwide-elections/)。仅初始 01-15 内容属窗，页首 10–11 月更新不前置。初稿主要是公开治理计划，所述来源凭据计划不等于当日部署或效果，不据此收技术性能结论。各机构后续检查、剩余待办见下。混元保持停止。

### 三项已定位替换

以下为初筛时的定位与核查问题，处置以「差分续核」为准。

- R420 [2312.03209v1](https://arxiv.org/abs/2312.03209v1)→[v2](https://arxiv.org/abs/2312.03209v2)，v2 原历史提交 01-12 09:26:45Z。待核缓存块选择、误差/加速表和作者备注差分，不能由大小不变判断。
- R451 [2401.05566v1](https://arxiv.org/abs/2401.05566v1)→[v2](https://arxiv.org/abs/2401.05566v2)，v2 原历史提交 01-12 02:34:39Z，v3 01-17 20:26:01Z 不在本窗。仅比较对防御评估结论有无新增聚合或反证；不提取风险构造、触发、规避及复现。
- R466 [2401.06102v1](https://arxiv.org/abs/2401.06102v1)→[v2](https://arxiv.org/abs/2401.06102v2)，v2 原历史提交 01-12 17:54:18Z，v3 至 05-30。待核源/目标读出条件是否更改、对照是否变更。以上均由原榜 R 位置和历史记录联证当窗更新，不把提交当公开，不改首发日期。

### Anthropic 介绍的日期歧义

[同期研究目录原档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)的同一官方介绍 slug 字段 `publishedOn=2024-01-14T22:10:00.000Z` 是北京 01-15 06:10；[当前作者页](https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training)可见 01-14，并给 `datePublished=2024-01-14T00:00:00.000Z`。不把网页字段当无争议时间，也不把介绍当第二次首发。R451 的 arXiv v2 按上一节独立核定；网页不代 v2 正文。即便机构介绍落窗，无相对于已公开论文的新增防御实验则不列另一候选；若取得明确历史原稿且含增量，只重开该机构事件。

### 差分续核

- R420：对 [精确 v1 HTML](https://arxiv.org/html/2312.03209v1) 与 [v2 HTML](https://arxiv.org/html/2312.03209v2) 整文提取，除版本标识和转换日志路径外无文本差异；官方 v2 备注新给[项目链接](https://fwmb.github.io/blockcaching/)，没有给新缓存决策、实验指标或运行说明。保留为链接新增，R 榜不重复入候选。
- R451：作者 v2 版本备注写补致谢，但实取两份精确 HTML 的结构差分还出现附录插图并顺延若干附录图号。只复核防御范围：两版 §9 Discussion & Conclusion 的正文（止于致谢前，去标签/规整空白）相同，SHA-256 `2563286f7f96600199d594aa65359454a4bc784fc1de43ec8b9410641ade2c96`；所见附录新增图位于风险构造附录，不据其支持新增防御效果，不提方法、图内容或复现。不作为当日可用防御增量。仍须非作者检查安全信号的排除边界。
- R466：对 [精确 v1](https://arxiv.org/html/2401.06102v1)→[v2](https://arxiv.org/html/2401.06102v2) 的 §§3、4.1–4.5、Table 2 与 Figs. 2/5 对读。图 2 caption 列举顺序、Fig. 5 排版及 §4.2 文字位置调整；机制、对照和 6/12 或早层反侧未变，不重复收当日候选。未以 v3/v4 反填。
- N60：HTML 未渲染，实取[精确 v1 PDF](https://arxiv.org/pdf/2401.06281v1)；开篇明确用既有图模型/变分原理重写教程，将离散扩散、连续版本放在共同推导下。未见当日追加能改变生成、训练或采样设计的命题；额外的解释性推导不自动入选。维持代表性排除。

## 机构项目指纹与公开证据

用北京窗折为 UTC `2024-01-14T16:00:00Z` 至 `2024-01-15T15:59:59Z`；六个匿名 GitHub API 请求返回 403，改取官方网页的 `payload.commitsRefRoute`，读取项目分支 ID、日切片、各 commit 原字段和下一页标记。提交时钟不是公开证明。

- Qwen：[Qwen 主线日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)只含 [73b34d4](https://github.com/QwenLM/Qwen/commit/73b34d4a9d32b2cf5c40c10ccd4e1a749deb6b50) 和同修复的合并 `204c2c59`，无下一页。[UTC 04 时公开事件原件](https://data.gharchive.org/2024-01-15-4.json.gz)中 `34819637213` 在 04:50:49Z 公开 push 主分支该合并对象。补丁改变的是加载开关语义：显式规定非 ZeRO-3 才打开 `low_cpu_mem_usage`，ZeRO-3 下仍显式关闭；不据此说原路径已错误地同时开启。作为本日纠错信号交独立判断，须对读当期 loader 默认/初始化约束和项目配置，不能由单 diff 推出 GPU 兼容或节省比例。[Qwen-VL main 查询](https://github.com/QwenLM/Qwen-VL/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)没有定位分支对象，不代表零发布。
- DeepSeek：[MoE 项目日切片](https://github.com/deepseek-ai/DeepSeek-MoE/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)只返 [80af6ea README 修订](https://github.com/deepseek-ai/DeepSeek-MoE/commit/80af6ea9ac7756984defd4b615cd2f8039f6a6f1)，[UTC 07 时原件](https://data.gharchive.org/2024-01-15-7.json.gz)的公开 PushEvent `34822519277` 于 07:42:29Z 指向该对象。对读 [前一版本的脚本](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-MoE/4b411c7d2bed2afa49af93a8bce35d19d100c895/finetune/finetune.py) 与 [本版脚本](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-MoE/80af6ea9ac7756984defd4b615cd2f8039f6a6f1/finetune/finetune.py)，FlashAttention 2 默认、4/8-bit 载入此前已存在。README 新列两种作者配置和 ZeRO-3 约束，不是新默认或实测普遍容量，不单列机制候选。[DeepSeek-LLM 主线](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)分支对象存在，结果空、无下一页；两项目不代机构历史全表。
- 智谱：[ChatGLM3 主线返回](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)两项，末页结束，`pushedDate=null`。[cea1b23](https://github.com/zai-org/ChatGLM3/commit/cea1b23b6d26d77e52001d0a42bb19c56af33521)在北京 13:57:46 的提交真实修改流式/非流式输出及 embedding usage 模型；字段存在不证明客户端兼容或标识可跨 chunk 关联。另一项 `8460508` 为分支 merge。关联 pulls API 403，历史网页的延迟元数据入口 400。以该库 ID `710159073`（当年 `THUDM/ChatGLM3`）或两完整 SHA 解析 [2024-01-15 UTC 05 小时原件](https://data.gharchive.org/2024-01-15-5.json.gz)至 [UTC 15 小时原件](https://data.gharchive.org/2024-01-15-15.json.gz)，各片解压到尾；这些片内没有把两个对象连到公开分支的 PushEvent 或 PR。#738、#739 的当日讨论不提这两个对象。这里只主张未证实公开日期，不声称无发布；隔离 `cea1b23`，只在取得含该 SHA 的当窗原始 PR/推送/可定日主分支快照时重开。
- 百度：[ERNIE main 网页切片](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)的 `currentCommit.oid` 为空，不等窗口无提交；需核当时分支或具名项目公告。
- 分支补核：[Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)定位到真实分支对象，窗口为空、无下一页；[Qwen 博客至末页](https://qwenlm.github.io/blog/page/9/)最近 2024 条目为 01-23。[ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)和 [release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release%2Fv1.5/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)也定位真实分支对象，本窗均空且无续页；不据这两个分支代替缺失的历史技术索引。

### Seed：复现请求头、分页与窗口

[官方论文页](https://seed.bytedance.com/en/public_papers)所载的 [公开前端 bundle](https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/flow/ai_official_website/88329/static/js/main.be78e076.js)（SHA-256 `21c4a3d25628d1b5af0b97c9c2373c490d0805fc9c544e8c7c7961253825d1d1`）在 API 客户端设置 `x-tt-locale`，将 `en` 映射到 `US`、`zh` 映射到 `CN`。只加 `-H 'x-tt-locale: US'` 或 `-H 'x-tt-locale: CN'`，无需 Cookie 或 `Accept-Language`，复现 [文章接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=false)在 `publish_year=2024&count=20&order_desc=false` 下的两类：

| Header | 论文 `article_type=1` | 博客 `article_type=2` |
| --- | --- | --- |
| `x-tt-locale: US` | 页 0/20/40 实返 18/17/12，total=52，40 结束 | 页 0/20 实返 1/1，total=31，20 结束 |
| `x-tt-locale: CN` | 页 0/20/40 无实体，total=52，40 结束 | 页 0/20/40 实返 0/2/0，total=43，40 结束 |

停止按 `has_more=false`，不是按空页或 total 猜测。US 论文可见最早的 `sub_article_list[].ArticleMeta.PublishDate=1705593600000` 为北京 01-19；两 locale 所见博客也不落本窗。论文第一页 US / CN 重放响应 SHA-256 与旧缓存完全一致，分别为 `8e73d704729da0e65718a9d38f1c19a2bdf893c3593c9375b9e695ae9a4c9392` / `ad341a2ff6d5846a4441e674f106610b951446cb837b579adca6c5999852f13a`。日期字段是目录口径，不证论文首发；声明总数与实体数差额仍为外部缺口，只有获得本窗官方实体清单或具名原文再重开。

### 其他机构实取边界

- Google：[Google Research 月档](https://research.google/blog/2024/01/)的 01-12、01-18 之间没有 01-15 博客；[DeepMind 新闻页 9](https://deepmind.google/blog/page/9/)与[上溯页 10](https://deepmind.google/blog/page/10/)的可见段跨本日。另恢复 DeepMind 正式出版目录：页 6 止于 01-17，[页 7](https://deepmind.google/research/publications/page/7/) 从 01-17 至 2023-12-10，连续日期条目从 01-16 跳到 01-11；[页 8](https://deepmind.google/research/publications/page/8/) 从 2023-12-09 接上。读取原页 269 总数及倒序记录，只证当前目录无 Jan 15 标注条目。同步 [Google Research Year 2024](https://research.google/pubs/?category=2024) 的正确筛选是 `category=2024`，首屏 1–15/730，`year=2024` 被忽略；数据粒度只到出版年。抽核同页 [Code Editing](https://research.google/pubs/generative-model-integration-with-code-editing/) 与 [MetaMix](https://research.google/pubs/metamix-meta-state-precision-searcher-for-mixed-precision-activation-quantization/) 的官方详情不提供这日的公开时钟。该正式源仍缺可定日的原始切片，不能分页扫 730 条冒充逐日覆盖；只对有历史日期的目录或具名首发/修订原件重开。
- Meta 的 [01-19 Research 原样档](https://web.archive.org/web/20240119022346id_/https://ai.meta.com/research/)为策展；[Engineering 一月目录](https://engineering.fb.com/2024/01/)可见卡日期由 01-18 跳到 01-11。对 [fairseq](https://github.com/facebookresearch/fairseq/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)、[Llama](https://github.com/meta-llama/llama/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z) 和 [Llama recipes（今 cookbook）](https://github.com/meta-llama/llama-recipes/commits/main/?since=2024-01-14T16%3A00%3A00Z&until=2024-01-15T15%3A59%3A59Z)本窗主线 API 网页切片，分支对象都存在，返回均空、无下一页，不代 FAIR 论文历史日目录。
- 智谱 [官方中文 Research](https://www.zhipuai.cn/zh/research)复取成功。其[公开页面 bundle](https://www.zhipuai.cn/_next/static/chunks/app/(frontend)/%5Blocale%5D/(routes)/research/page-dbb507db4bffb18e.js)在“加载更多”使用 `page=nextPage`；默认 all 页的 RSC 明示 `nextPage=2, hasMore=true`，[第二页](https://www.zhipuai.cn/zh/research?page=2) 明示 `nextPage=3, hasMore=false`，其最早 `createAt=2025-12-07T16:00:00.000Z` 为北京 2025-12-08。可见日期不覆盖本窗，不能当成立前不存在或零命中。ChatGLM3 的具名公开日期缺口仍按上一节隔离。
- Moonshot 的 [01-18 旧站原样档](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)为前端壳；核作者项目 Kimi-Audio（官方 GitHub repo `createdAt` 2025-04-25），不能代当期 Kimi 服务公告。百度的 [01-14 旧站原样档](https://web.archive.org/web/20240114134503id_/https://yiyan.baidu.com/)为 1,812 字节 JS 壳，已有在轨项目切片见上。MiniMax 的 [01-12 旧站近邻](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)为 379 字节占位页；[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)项目 `createdAt` 2025-01-14 的记录不是 2024 的历史索引。各自当前技术目录无本窗日期切片，已有原档不证「无发布」。可接受替代是带历史日期和正文链接的第一方索引、可重放的历史目录接口，或具名当窗官方原件，逐机构定点恢复。
- 逐入口原页补核：[Kimi Platform Blog](https://platform.kimi.com/blog)首份 HTML 的日期卡从 2024-05-29 到 2025-11-07，没有可见更早页链接；[ERNIE 中文博客](https://ernie.baidu.com/blog/zh/)预置日期卡从 2026-04-15 到 2026-11-11；[MiniMax 英文](https://www.minimax.io/blog)与[中文原入口跳转后](https://www.minimax.cn/blog)首份 HTML 的最早日期卡分别为 2025-10-27 和 2025-01-15，[Agent Tech Blog](https://code.minimax.io/docs/techblog)重定向到现代 MiniMax Code Research；[DeepSeek 当前主页](https://www.deepseek.com/)的可见新消息不是历史论文目录。停止在各入口实见的日期卡和上段历史档，不把现代页面的最早点当机构首发，不通过不同主题或跨年扫站填缺口。

## 主题续筛及第二批准入建议

新增题摘不是首批九项的独立准入结论。以下标记是原榜序号，只有对现有机制的增量能被当窗原件验证时才纳入：

| 主题 | 原榜发现与判定问题 |
| --- | --- |
| GPU 与生成运行时 | N6 [Minuet](https://arxiv.org/abs/2401.06145v1)拟入：同一稀疏卷积流水线中索引构造与执行瓶颈分别处理，分开核 map 与总网络；N32 [DCNv4](https://arxiv.org/abs/2401.06197v1)拟入：无 softmax 聚合与访存改造改变不同设计变量，分别验证收益归因。N7 [AAMDM](https://arxiv.org/html/2401.06146v1)拟限范围入：§§3–4 有同一运动设置的两段式与去模块消融；保留粗生成/细修的局部预算取舍，不作真实 VLA 控制闭环或通用延迟证据。 |
| 训练与可学性 | N87 [KD 配置](https://arxiv.org/abs/2401.06356v1)拟入：匹配度量改变教师偏差传递，查是否跨学生尺寸仍稳定、是否为整体超参搜索所得；N113 [AboutMe](https://arxiv.org/abs/2401.06408v1)拟入：把页面过滤视为数据人群与主题选择而非纯质量阈值，以自述样本不能推断全网；N144 [Kun](https://arxiv.org/html/2401.06477v1)拟入：把反向指令合成与答案复筛分开，§4 有 seed/合成/混合比较但生成与筛选成本不能由下游成绩抵销；N198 [TransliCo](https://arxiv.org/abs/2401.06620v1)拟入：同句转写作为配对干预，比较文字与语言差异及词表影响；N206 [增强多样性](https://arxiv.org/abs/2401.06643v1)拟入：最高词汇多样性和最高任务收益由不同设置取得，查基线与任务稳定性；N251 [Easy-to-Hard](https://arxiv.org/abs/2401.06751v1)拟入：控制数据难度与标签成本，对多个难度定义和同源硬题核外推，区分难度与噪声。 |
| Agent、上下文和检索 | N66 [ICR](https://arxiv.org/abs/2401.06301v1)、N71 [MuGI](https://arxiv.org/abs/2401.06311v1)拟入：分别检查候选示例替换和伪文档聚合，必须分列附带模型调用；N105 [ModaVerse](https://arxiv.org/abs/2401.06395v1)拟入：文本契约替代输出潜空间，质量、模型可替换性和漏失的模态信号须区分；N155 [AntEval](https://arxiv.org/html/2401.06509v1)拟入：以同一真人评估集看合成互动的迁移缺口，不能称可替代真实互动；N166 [INTERS](https://arxiv.org/html/2401.06532v1)拟入：有删同族任务的域外对照与等量 FLAN 对照，须区分数据量、可迁移监督与检索系统增益；N233 [稀疏词表](https://arxiv.org/abs/2401.06703v1)拟入：短 posting list 能解释检索成本变化，但需要同时核索引、扩词和训练开销。 |
| 表征与测量 | N83 [AffordanceLLM](https://arxiv.org/html/2401.06341v1)拟限范围入：比较图像 affordance 定位和伪深度消融，视觉热区不能证明动作可行；N179 [翻译 judge](https://arxiv.org/abs/2401.06568v1)拟入：控制参考与源语言能区分两类可见证据，防止把 judge 可读原文等同于忠实评价；N200 [OOP](https://arxiv.org/html/2401.06628v1)拟限范围入：普通代码测试之外覆盖类契约与执行结果，题目与人群不同，不把跨 benchmark 差直接都归因于 OOP 能力；N205 [语义继承](https://arxiv.org/abs/2401.06640v1)拟入：轻量重述揭示模型可能依赖表面手势，查对照、条件和反例，不作总体能力判词。 |
| 其余替换 | 18 组初筛的定位与决策见下表；主题复扫点名的另外九组见「补核替换」。 |

第三趟按含糊题目和主线关键机制补查：N235 [Multi-Candidate Speculative Decoding](https://arxiv.org/abs/2401.06706v1) 和 N140 [Batch-ICL](https://arxiv.org/abs/2401.06469v1)优先交校准。前者从单候选到多个候选并保持目标分布，须核采样设定、接受路径、草稿/校验批开销；不是把较高接受率直接解释为时延加速。后者用分开的单示例前向聚合，能从机理上回避某类输入顺序依赖，但需区分并行批成本、模型内部访问和适用任务。

- 其余明确机制拟交准入：N5 [DFU](https://arxiv.org/abs/2401.06144v1)的跨训练分辨率 score 参数化，纯零样本与外加微调须分开；N53 [SCARIF](https://arxiv.org/abs/2401.06270v1)将加速器采购的隐含碳与运营成本分账，厂商报告拟合不等生命周期实测；N63 [FourierDiff-NCA](https://arxiv.org/abs/2401.06291v1)的局部传播与跨尺度全局沟通，保留一般生成机制，不使用其医学样本部分；N72 [MIA-VSR](https://arxiv.org/abs/2401.06312v1)按时序相似跳过空间块计算，须区分 FLOPs、峰值内存和设备时延；N120 [UPDP](https://arxiv.org/abs/2401.06426v1)检查归一化约束下移除深度的块边界和渐进迁移；N130 [RotationDrag](https://arxiv.org/abs/2401.06442v1)指出特征随旋转变化，比较点跟踪与编辑代价，不拿视觉偏好作生产质量保证。
- 多模态与理论边界拟交准入：N102 [LCB-net](https://arxiv.org/abs/2401.06390v1)核同步上下文提供稀有专名的收益、干扰和时间窗口，分列有偏/无偏错误率；N139 [DocMT](https://arxiv.org/abs/2401.06468v1)核双语文档监督仍出现目标语言错误的任务边界，不把榜单优胜当机制；N196 [Motion2VecSets](https://arxiv.org/abs/2401.06614v1)核全局 latent 与局部时空刻画在稀疏观测下的差别，不是 action-conditioned 预测；N213 [遮挡评价](https://arxiv.org/abs/2401.06654v1)核遮挡策略是否改变解释器排序，区分模型域外程度与指标；C288 [RS-DMC](https://arxiv.org/abs/2401.06325v1)、C302 [SHB](https://arxiv.org/abs/2401.06738v1)分别核采样复杂度与批量/噪声下的优化边界，不外推到图像扩散的网络墙钟或深度非凸模型。
- 代表性不纳入：N19 摘要只提出 CLIP 集成，未声称可判别的表示增量；N126 的工业 CAD 能力不由该工作证明通用工具编排，N132 的传统 BFT 逻辑证明不支持 LLM Agent；N186 的多语文档映射为指定检索集合的比较，未分出新的基础表示、索引或成本约束。N159 是知道静态图下的局部动态追踪，不把手工估计假设类比成 learned transition。N85、N108、N182、N258 与两个防御候选的定点复查见下，不在这组排除。

### 本轮定点后续

- N85 [精确 v1](https://arxiv.org/html/2401.06345v1) 的 Method 中确有从粗/细采样差导出质量方向，并用语义一致性做按输入 prompt 调整；保留为设计候选，不因整体图感上升假定编码器或模型能力单独提高。N182 [§3/全景增强](https://arxiv.org/html/2401.06578v1#S3)拆开处理全景边缘的语义和像素，N108 [实验](https://arxiv.org/html/2401.06400v1#S5)确认 CLEVR-Human 非医疗子集有分步/一次子问对照；这三项从上文问题改为作者暂定，限制见报告。
- N258、N53、N130 的精确 v1 HTML 无可用技术正文，以 arXiv 精确 PDF 与系统 PDFKit 对读对应章节/表；不需要较新的论文版本补正文。N176、N203 的暂定证据仅为防御评估分账、有效性条件与一般限制，未纳入攻击复现材料。
- [N138](https://arxiv.org/abs/2401.06466v1) 的波斯语词表扩展与继续训练同时变化，作者摘要的跨语收益/保留英语不足以区分独立词表决策，保留版本案例线索而非此窗机制候选；[C291](https://arxiv.org/abs/2401.06387v1) 是特定语音带宽扩展的双流 CNN 任务，不据单设备的相对实时倍数支持跨模态服务改动；N215、N212 为一般网络或编译器测试，不满足服务大模型的主题约束，不做相关操作性审阅。此处排除供非作者分层抽检，不适用日期推断。

### Qwen 精确 loader 证据，待非作者判断

[固定提交 requirements](https://raw.githubusercontent.com/QwenLM/Qwen/73b34d4a9d32b2cf5c40c10ccd4e1a749deb6b50/requirements.txt)锁定 `transformers==4.32.0`；[entrypoint 精确代码](https://raw.githubusercontent.com/QwenLM/Qwen/73b34d4a9d32b2cf5c40c10ccd4e1a749deb6b50/finetune.py)的 `model_load_kwargs` 确实传入 `from_pretrained`，未只留死变量。对应 [Transformers v4.32.0 loader](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/modeling_utils.py#L2294-L2370) 的入口默认 `None`；`device_map` 非空时有额外要求，且低 CPU 内存模式要求 Accelerate，明确拒绝 ZeRO-3 同开。其[实例化分支](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/modeling_utils.py#L2864-L2876)先选 `zero.Init`，否则才在相应低内存模式选择 empty-weight 初始化。

窄差额：原 Qwen 未对普通无 `device_map` 的非 ZeRO-3 loader 显式打开低峰路径，新版打开它；ZeRO-3 分支前后都关闭，未修复「两边本来同时开」的假问题。不能将软件路径等价为没有 CPU RSS 成本、正确设备放置或 QLoRA/FSDP/ZeRO 兼容。当前仅用公开日期、源码和上游同版前提提出纠错，未运行训练或加载。

### 其余替换：精确版本与差分

以实际 R 栏为日期依据，用官方 version history 绑定精确版本（星期五 14:00 ET/19:00Z 是名义截点而非发布时间）。下列 18 组两版均已取回 HTML；报告 §4 已落七项作者建议准入的修订证据，其余保留排除理由，均未代签：

| 榜位及版本 | 差分或明确待核 |
| --- | --- |
| R311 [2106.03180v4](https://arxiv.org/html/2106.03180v4) 对 v3；R329 [2210.06015v3](https://arxiv.org/html/2210.06015v3) 对 v2 | HAT-Net v4 §4.3 新增 Table 6 消融，交独立判断：固定 HAT-Net-Small/Mask R-CNN 与 COCO val2017，固定局部网格，调全局下采样，表中默认 303 GFLOPs / 框 AP 45.2 与更强下采样 291 GFLOPs / 44.6；这是旧机制的新取舍证据，不是 GPU 延迟。EC-NAS 的跨卡小空间实验 Fig. 4、97% 构建资源节省口径 Table 4 和精度/能耗前沿在 v2 已有；v3 重述，未发现这些点的新增对照。 |
| R333 [2211.08332v4](https://arxiv.org/html/2211.08332v4) 对 v3；R363 [2306.09910v3](https://arxiv.org/html/2306.09910v3) 对 v2 | 前者仅机构/致谢差分；后者提取正文仅版本元数据和转换日志路径。当前无新机制/评价证据。 |
| R368 [2307.01163v3](https://arxiv.org/html/2307.01163v3) 对 v2；R372 [2307.06857v3](https://arxiv.org/html/2307.06857v3) 对 v2 | R368 v3 Fig. 4 公开重置后预训练损失反弹/恢复曲线，App. E.1–E.2 新增重置频率及同尺寸多语预训练对照：125M RoBERTa、相同 50GB/100 语种语料下，泰语相同适配方案 49.4→55.0；不同规模的 XLM-R 不是其因果对照，不能推出普遍迁移或源语言无回退。R372 Table 1 加 WMT14 法译英/德译英，并分使用/不用 logprob 的最优对照；不能将无接口的方案与有内部概率结果合并。两项新增评价交独立判断，R372 随后须核候选预算。 |
| R388 [2309.04027v2](https://arxiv.org/html/2309.04027v2) 对 v1；R389 [2309.04076v3](https://arxiv.org/html/2309.04076v3) 对 v2 | R388 摘要新增可用链接，旧的待开放说明消失；[作者代码路径历史](https://github.com/google-research/google-research/commits/master/tide_nlp/)已列 2023-09 的 [初始代码](https://github.com/google-research/google-research/commit/c6a42c6665694d9fa88270523bceab5c8636db24)和 [替换样例的字典](https://github.com/google-research/google-research/commit/21634afe1d10e13f0dc078bda926dd3c043d2ff3)，[单独字典库 main 历史](https://github.com/google-research-datasets/TIDAL/commits/main/)亦止于 2023-09；两历史末页均无下一页。未见本窗 artifact 变更，不把提交时钟或 v2 文稿链接称为精确的首次发布。R389 v3 保留 V100、batch 100 的服务器对照口径；能耗/碳排仍为计算器估计，不是测得整机用电。本轮未找到新的估计协议或对照结果。 |
| R406 [2310.13459v2](https://arxiv.org/html/2310.13459v2) 对 v1；R407 [2310.14403v3](https://arxiv.org/html/2310.14403v3) 对 v2 | R406 将近端内迭代伪代码移为式 (5)，Table 1 / Theorem 6.2 / Corollary 6.4 的假设与速率未见变化；补充 1-SCLI 定位及已有显式 Halpern 路线，不能沿用 v1 的宽泛「此前无显式方法」表述。不作为新收敛结果。R407 的 §4.2 将 Reflexion 预算明确为 ALFWorld 10 轮、WebShop 3 轮，旧只写 10；以实际 Tables 3–4 caption 定位，正文双写 Table 4。既有数值不因此新增，不写成等成本。 |
| R410 [2311.01797v3](https://arxiv.org/html/2311.01797v3) 对 v2；R414 [2311.08640v2](https://arxiv.org/html/2311.08640v2) 对 v1 | R410 §§3–4 核 Theorems 1–2 的正文差分，含 kernel 展开换行及图引用改写，未见定理适用域或结论实质变化；不据此加强隐私断言。R414 的互标机制已在 v1；v2 §§3.1、4 Table 1、Fig. 2 新增 ATIS/Snips 任务型语义解析及随金标数变化的 SFT 对照，先按新增适用范围复核，不把较少金标偷换成较少总预算，教师 API 和多段学生训练仍收费。 |
| R417 [2311.18787v2](https://arxiv.org/html/2311.18787v2) 对 v1；R433 [2312.14890v3](https://arxiv.org/html/2312.14890v3) 对 v2 | R417 §§4.1–4.2 保留网络混合约束、随机/全批次领先收敛项及 Fig. 6 拓扑对照；更新式移入附录，补小节组织，不由此称新增通信成本结论。R433 v3 §§4.3、5.3 新增对分数受微调影响的检查，只交独立复核基准稳健性的聚合反证和评价边界，不提可用于规避测试的操作。 |
| R435 [2312.17279v2](https://arxiv.org/html/2312.17279v2) 对 v1；R444 [2401.04531v2](https://arxiv.org/html/2401.04531v2) 对 v1 | R435 加混合 CTC/RNNT 示意图；§3.3 的卷积/Attention 缓存边界只改图号，Table 2 延迟标题换行、单位标注省略，数值与条件未变；v2 结论移除多延迟训练必优于单延迟的概括，不作 v2 结论或新 cache 收录。R444 Tables 4–5 分数及正文排序实际变更，不能沿用旧稿的 Mistral 30.4 / Llama-2-13b 28.4（v2 正文改为 40.0 / 36.8）；先按纠错复核。论文单凭数表不足以证明为何变动、是否由某个模型改进造成。 |
| R460 [2401.05883v2](https://arxiv.org/html/2401.05883v2) 对 v1；R465 [2401.06080v2](https://arxiv.org/html/2401.06080v2) 对 v1 | 前者修正术语并在 Table 4 caption 补原训练池 45K，数值/方法不变；后者仅等贡献的署名排列说明。不得将昨天首次评审的 RM 正文再次计作今日增量。 |

精确 HTML 和规范化文本镜像按 `/private/tmp/asd-0116-r-<精确版本>.html/.txt` 定位。只在明确新证据或共同误判时扩大复查，不把全文下载当审阅完成。

### 补核替换

九项在 Mon, 15 Jan 24 原榜 Replace 段确认身份；取原版和当窗版本的标题、小节、段落、表与 caption 定点比对。提交时间只用来选版本。无额外作者准入；下列有反证、纠错或安全信号仍进入独立抽核：

| 榜位及一手版本 | 作者处置 |
| --- | --- |
| R349 [2304.06815v2](https://arxiv.org/html/2304.06815v2) → [v3](https://arxiv.org/html/2304.06815v3) | §4.1/Table 2 的随机三样本、BM25 与其分差在 v2 已有。v3 Table 2 新增 CodeT5+，Java/Python BLEU-4 为 19.83/18.85，未改变原表中 BM25 的 22.87/21.78；这不是等训练或等推理预算。§5/Table 11 是挑选的三正、三反例；v2 已有主性能与 higher-shot Table 9。新增回顾与基线不改变本窗机制判断，不重复收。 |
| R360 [2306.01393v2](https://arxiv.org/html/2306.01393v2) → [v3](https://arxiv.org/html/2306.01393v3) | 主文小节、段落、表和图题归一后无差异；不把重列当新词元化结论。 |
| R396 [2309.14129v2](https://arxiv.org/html/2309.14129v2) → [v3](https://arxiv.org/html/2309.14129v3) | 仅核聚合防御评价：§5/Table 1 的第二套识别器 WER 反侧在 v2 已有，v3 只更清楚标指标方向和空格，未改变数值或合格边界。v3 加作者资源地址；[项目分支元数据按窗上界切片](https://api.github.com/repos/eurecom-asp/spk_anon_nac_lm/commits?sha=dev&until=2024-01-15T15%3A59%3A59Z&per_page=10)最后提交为 01-11 13:44:12Z，不能从提交或文稿链接反推本窗有新的可采防御 artifact。未留再合成步骤或语音样本。 |
| R409 [2310.18152v2](https://arxiv.org/html/2310.18152v2) → [v3](https://arxiv.org/html/2310.18152v3) | §4.5 的 Algorithm 1 说明修正到 prompt 小节的交叉引用；关键训练文字、表和 caption 未增新对照。不因重列扩展图结构机制。 |
| R411 [2311.01811v1](https://arxiv.org/html/2311.01811v1) → [v2](https://arxiv.org/html/2311.01811v2) | 仅核评价层：同一 Table 3、12 人和 5 个基准片段，跨语偏好仍是原样本；§4.2 重述评价情形，另补致谢。新措辞不证明人评规模、题材或泛化边界改变。 |
| R424 [2312.06131v1](https://arxiv.org/html/2312.06131v1) → [v2](https://arxiv.org/html/2312.06131v2) | 表、图题与技术段落不变，唯一新增段是资助致谢。未发现 I/O 机制或测量改变。 |
| R438 [2401.00280v1](https://arxiv.org/abs/2401.00280v1) → [v2](https://arxiv.org/abs/2401.00280v2) | 版本历史与榜位已合；两版精确 HTML 的小节、段落、图题、表行归一后相同。仅用差分确认未新增可采的独立防御聚合证据，不收流程、素材、策略或复现。 |
| R445 [2401.04679v3](https://arxiv.org/html/2401.04679v3) → [v4](https://arxiv.org/html/2401.04679v4) | 技术段落、表和图题归一后无差异；不把 v4 重列当新参数适配机制或训练结果。 |
| R464 [2401.06071v1](https://arxiv.org/html/2401.06071v1) → [v2](https://arxiv.org/html/2401.06071v2) | Fig. 1 的断字和标点调整，机制段落、表值和评测条件无变；不使用 01-15 06:29:17Z 才提交的 v3 代替本榜 v2。 |

21 组原定点与这九组共 30 个具名差分，非 160 项替换全文扫描。精确 HTML 补核本地镜像按 `/private/tmp/asd-0116-more-<精确版本>.html` 定位；复核优先用以上固定第一方版本与共享原榜。
