# 2023-06-10 Daily：机构来源回执与 Ch24 MusicGen PRE

来源窗为北京时间 2023-06-09，UTC `[2023-06-08T16:00:00Z, 2023-06-09T16:00:00Z)`。目录捕获、页面印刷日、提交/创建和发布事件分别记录。以下给主协调合入 §2/§5；不代表主题 arXiv 筛选或整日验收。腾讯不访问；MiMo 既有不适用判断不变。

## 机构当窗结果

| 来源 | 实取、停止范围与建议状态 |
| --- | --- |
| SRC-OPENAI | **已检查**（Research 目录与官方 RSS）。当窗 [Research 原页](https://web.archive.org/web/20230609143904id_/https://openai.com/research) 200，近端日期 05-31、05-09；[RSS](https://openai.com/news/rss.xml) 解析 1,481 个日期，本窗 0，最近前后条目为 06-01 07:00Z 与 06-13 07:00Z。两条是不同来源的日期，不互换；不外推到未进 RSS 的作者仓。 |
| SRC-ANTHROPIC | **已检查**（可见的旧 Research 与 News）。[同窗 Research](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research) 200，可见近端 05-24、05-04；[旧 News 归档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 200，包夹 05-24、06-13，未见本窗条目。后者是后来捕获的带原发布日期旧目录，不是 06-09 快照。 |
| SRC-GOOGLE-AI | **受阻**（余下仅限缺日锚/制品旧权限）。官方六月 Blog [第 1 页](https://research.google/blog/2023/06/) 、[末页](https://research.google/blog/2023/06/?page=2) 均 200，实际 12＋4 条，页面日期 06-09 唯一为下面的 EditBench，页间 06-09→06-07。[同窗 Publications 原页](https://web.archive.org/web/20230609021601id_/https://research.google/pubs/) 200，引用的相同静态路径实际重放落在 [06-10 03:34:30Z](https://web.archive.org/web/20230610033430id_/https://research.google/static/data/publications-e34cd0db2d9ae9dde66db5352ebc90a95104ce436738c4defda06e81292d8415.json)；解析 14,974 条、2023 年 261 条。它是按年目录，不可按 06-09 证明零；EditBench 同名归入 2023 的 [pub52226 对应项](https://research.google/pubs/imagen-editor-and-editbench-advancing-and-evaluating-text-guided-image-inpainting/)，此前已有精确 arXiv 版。[同窗 DeepMind Blog](https://web.archive.org/web/20230609104558id_/https://www.deepmind.com/blog) 200，首页最新可见日期 06-07，其次 05-25；未覆盖整个 Research 日档。 |
| SRC-META-AI | **受阻**（档案及逐制品权限边界），两篇现有候选保持归属。[同窗旧 Blog 首页](https://web.archive.org/web/20230609022830id_/https://ai.facebook.com/blog/) 200，最新可见日期 05-22；首页显示 Page 2，同窗精确 Page 2、旧 Research 和 FAIR Publications 的 CDX 200 查询无可回放记录。作者 MusicGen 正例见下；不能由 Blog 首页无命中否定作者发布，也不能由两篇论文覆盖全机构。 |
| SRC-QWEN | **受阻**。对 `qwenlm.github.io/` 当窗精确 CDX 200 无记录，[QwenLM/Qwen 的 main 日期查询][qwen] 无提交组。恢复同窗通义作者公告/技术仓的公开活动快照；现代 Qwen 仓过滤结果不是早期通义发布史。 |
| SRC-DEEPSEEK | **受阻**。对 `www.deepseek.com/` 当窗精确 CDX 200 无记录，[DeepSeek-Coder 的 main 日期查询][deepseek] 无提交组。恢复当窗技术公告或作者原件，不从现存代码模型倒推。 |
| SRC-MOONSHOT | **受阻**。对 `platform.kimi.com/blog` 当窗精确 CDX 200 无记录，[Kimi-K2 的 main 日期查询][moonshot] 无提交组。恢复 Kimi/Moonshot 当窗技术目录或有日期的公开原件；不以现代模型线构成历史下界。 |
| SRC-ZAI | **受阻**。官方 Research `www.zhipuai.cn/zh/research` 当窗精确 CDX 200 无记录，[ChatGLM-6B 的 main 日期查询][zai] 无提交组；[官方发布说明](https://docs.z.ai/release-notes/new-released)不能反填本窗。[作者 WebGLM 公告](https://github.com/THUDM/WebGLM#news)将代码和论文公开列为 06-14，排除这条具名疑点，不排除此日所有智谱材料。恢复早期 Research/GLM 带日锚的原件。 |
| SRC-BYTEDANCE-SEED | **受阻**。2023 英文论文接口读 10＋1 至无下一页，2023 英文博客、中文论文和中文博客分别有响应、均为 0 条和无下一页；真正缺口是旧英文总数异常，详见下文。 |
| SRC-BAIDU-ERNIE | **受阻**。对 `ernie.baidu.com/blog/zh/` 当窗精确 CDX 200 无记录，[PaddlePaddle/ERNIE 的 main 日期查询][baidu] 无提交组。[百度 Q2 财报](https://ir.baidu.com/static-files/e8e5530d-d078-43f4-82f8-571ae9f94e6d#page=2)将 ERNIE 3.5 模型推出记为 5 月，既不为该发布入本窗，也不替代 6 月技术博客。恢复当窗技术正文与公开日期。 |
| SRC-MINIMAX | **受阻**。对 `www.minimax.io/blog` 当窗精确 CDX 200 无记录，[MiniMax-01 的 main 日期查询][minimax] 无提交组；[现行 Agent Tech Blog](https://agent.minimax.io/docs/techblog)现跳到 MiniMax Code，不能恢复当窗。恢复历史中英文技术目录、当窗模型/Agent 技术公告或有原日期的作者原文。 |

六条 GitHub 联合对照均为实际 HTTP 200 响应：嵌入的 `payload.commitsRefRoute` 有 `currentCommit`，回显 `2023-06-08T16:00:00Z` 至 `2023-06-09T15:59:59Z`，`commitGroups=[]`，不扩到其他仓、分支或 release。CDX 用精确 URL、同一秒级边界、`statuscode:200`；空表示该查询未恢复捕获，非页面或机构无发布。各项重开条件只用于恢复具体缺口；不支持候选、Books 或全覆盖断言。

[qwen]: https://github.com/QwenLM/Qwen/commits/main/?since=2023-06-08T16%3A00%3A00Z&until=2023-06-09T15%3A59%3A59Z
[deepseek]: https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-06-08T16%3A00%3A00Z&until=2023-06-09T15%3A59%3A59Z
[moonshot]: https://github.com/MoonshotAI/Kimi-K2/commits/main/?since=2023-06-08T16%3A00%3A00Z&until=2023-06-09T15%3A59%3A59Z
[zai]: https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-06-08T16%3A00%3A00Z&until=2023-06-09T15%3A59%3A59Z
[baidu]: https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2023-06-08T16%3A00%3A00Z&until=2023-06-09T15%3A59%3A59Z
[minimax]: https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2023-06-08T16%3A00%3A00Z&until=2023-06-09T15%3A59%3A59Z

### 具名日期与恢复点

- **Google EditBench**：[06-09 博文](https://research.google/blog/imagen-editor-and-editbench-advancing-and-evaluating-text-guided-image-inpainting/)是有原文的当日公开事件，称完整公开的是 EditBench，明确没有公开 Imagen Editor 本体。方法和评测与 [2022 年首版](https://arxiv.org/abs/2212.06909v1)同一，不列新候选。[2023-02-03 的项目页回放](https://web.archive.org/web/20230203143528id_/https://imagen.research.google/editor/)已露出同一下载入口；[同名 GCS 对象](https://storage.googleapis.com/editbench/editbench.tar.gz)本次复取匿名 HEAD 200、`Last-Modified: 2023-01-29T22:19:40Z`、`x-goog-generation: 1675030780072371`、397,810,521 字节。这不是 02-03 匿名 ACL/成功下载证据，也不足以把 06-09 定为独立制品首次可得。重开：同期含实际字节的对象快照、公开 ACL 事件，或作者精确说明版别与实际开通日；另仅在取得带日锚的 Research/DeepMind 对应目录或作者原件时补未恢复部分。
- **Meta MusicGen**：直接获取 [Felix Kreuk 发布帖的 X 官方 oEmbed 原始 JSON](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FFelixKreuk%2Fstatus%2F1667086356927901696)（HTTP 200），其 `author_name`、`url` 和正文一致，明确宣布发布代码与模型，短链 [OkYjL4xDN7](https://t.co/OkYjL4xDN7)本次解析至 [官方 AudioCraft 仓](https://github.com/facebookresearch/audiocraft)。以同一帖 ID 的平台时钟 `(1667086356927901696 >> 22) + 1288834974657` 毫秒复算为 06-09 08:28:55.115Z，即北京时间 16:28:55.115，与嵌入正文所显示的 06-09 相合。可确认**同窗作者公开发布公告**，不从 GitHub/HF 创建字段推论；与 arXiv New #290 同家族，单列事件证据，不重复入候选、不挪论文日期。具体 Git tree、模型权重版本、HF Space 或各文件当时可匿名获取的精确时刻未证；重开只需具名仓/模型的同期公开快照、托管方可见性记录或明确版别的作者公告。Meta 目录剩余只在恢复当窗 FAIR Research/Publications 或旧 Blog Page 2 时重开。
- **Seed**：[2023 英文论文接口首屏](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)以 `x-tt-locale: US` 取 offset 0/10，共 11 个不同 ID，末页无下一页。可见 ID 为 52、51、13、27、24、16、17、29、15、18、22；最近可见 `PublishDate`（北京时间）为 05-25 与 06-13，目录值不单独授论文首公开日。[同一 2023 筛选的旧响应回放](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)实际 200：`total=12`，仍只返回同 11 个 ID，无下一页；它是后存的历年查询，不是 2023-06-09 页面。中文查询与中英博客空结果不修复计数差。重开：恢复列出第 12 项的旧页/接口，或 Seed 给出该项精确 ID、作者原件与可核日期，定点判断是否落窗；不把缺项、归属与覆盖宣告为零。

## Ch24 MusicGen PRE

**位置与差额通过，建议整合一段，不新建节点；未改书。** 核对的现状是 [Ch24「音频把时间推进、帧内细化和播放提交分成三层」](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层)：本节先用「下一 token」拆开时间主干、帧内处理与波形提交，紧接的 [同 patch 局部补全](https://arxiv.org/html/2510.12210v1#S3)已经覆盖跨 patch AR 配帧内/patch 内的 RVQ 补全和层数截短。上一节 IAR² 也已覆盖同位置先语义后残差的局部 head；[Ch23 已负责 RVQ 残差表示与可截断前缀](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#可截断前缀必须成为受训输入)。这些均不是重排不同时间帧的主干打包。建议插在「下一 token」总述后、同 patch 局部补全段前，保留两邻段及后面的播放约束。

- **写入的区别**：若逐帧逐码本串行，同帧粗到细及前帧完整历史都可读，但每帧占多步；若同帧完全并行，主干步数少却不读同帧其它码本。[MusicGen v1 §2.2 式 (7)、§2.4](https://arxiv.org/html/2306.05284v1#S2.SS2)的错位调度是另一选项：仅在前一步生成帧 1 / 码本 1 后，下一主干步可由不同 heads 一起预测帧 2 / 码本 1 与帧 1 / 码本 2。同组预测不互读，同帧较低编号已先到；没有保留严格逐帧串行的所有边，也不提前提交未补齐的波形。方法沿用已有 delay 方式，本次整合的是同一比较中的调度代价与条件边界，不署为首创。
- **可入书的对照**：[v1 §3.1、§4.3 Table 3](https://arxiv.org/html/2306.05284v1#S4.T3)，32 kHz 单声道、50 Hz、四码本、300M 消融，1,000 段 30 秒：Delay / Flattening / Parallel 的表列步骤为 1,500 / 6,000 / 1,500，FAD(VGG) 为 0.96 / 0.86 / 2.58；总体听评分分别 79.69 / 79.71 / 72.21，不能据近似均值宣称等效，Delay 的文本相关性分也未追平全展开。步骤只对主干调度有意义，头输出与采样、起尾 padding/对齐、重排与波形 decoder 仍须计费；原 codec 非因果。不写 4× 墙钟、实时、无损、等价重排或后续 stereo 结果。依赖质量优先时保留逐码本串行；需要局部逐层条件或播放协议时保留原有局部解码及已验 codec 路径。

建议源标记 `SF-2023-ARXIV-2306-05284`。此 PRE 审的是已经存在的相邻正文、独立差额和可采主张；Books 作者具体写入后需另核前后段及原件。不签写后或整日。

## Ch24 MusicGen POST

复核者：Codex 本会话（提供 PRE，未写 Books 正文或 Review notes）。**结论：实际写后通过**，仅限 `MULTIMODAL-GENERATIVE-PARADIGMS` 下 `SF-2023-ARXIV-2306-05284` 的新增段落与对应 Review notes。

- 回读 [Ch24 正文](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#音频把时间推进帧内细化和播放提交分成三层)：实际插入在「下一 token」总述和「跨 patch AR、patch 内 masked 补全」之间，两邻段未被替换。新增段落改变的是**主干步如何跨帧分组**，后段改变的是**同 patch 内如何细化**；前段波形提交条件仍成立。按 [v1 §2.2 式 (5)/(7) 与 §2.4](https://arxiv.org/html/2306.05284v1#S2.SS2)复算，两帧例的下一步确实并行预测帧 2 / 码本 1 与帧 1 / 码本 2，各由对应码本 head 从同一个主干状态出 logits；同组不互读，但帧 1 / 码本 2 可条件于之前已生成的帧 1 / 码本 1，不承诺完全串行分解的所有依赖。
- 回读 [v1 §3.1](https://arxiv.org/html/2306.05284v1#S3.SS1) 与 [§4.3 Table 3](https://arxiv.org/html/2306.05284v1#S4.T3)：1,000 段 30 秒、300M、32 kHz 单声道、50 Hz、四码本。错位 / 同帧并行 / 全展开的表列步骤为 1,500 / 1,500 / 6,000，FAD(VGG) 为 0.96 / 2.58 / 0.86；错位的文本相关性人评分 79.67 低于全展开的 82.03，表中 CLAP 亦为 0.35 对 0.37。正文只采用这些对照所支持的排序和表列步数，未把它们写成逐步尾部计数、墙钟、质量等效或首包证明；继续计采样、边界对齐、重排与波形解码。所用 EnCodec 非因果，保留既有局部解码与串行作为不同依赖要求下的选项。
- [Review notes](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#review-notes)实际一行能回链到 [本日 §4](../../10/README.md#4-证据与知识整合)的同版条目，准确标示依赖与步数边界、未复现。核对时实际段落在第 150 行、Review notes 在第 5748 行；两行不含末尾换行的 SHA-256 分别为 `98b45e66e4bfba57bdffb64b82f37020ee6927b3aef32813c677a19681994bb7`、`e4a49e528a29a128d8de787eee9cdadc9eef067cea91db1ef6e9a64a33871ff1`。

主协调可回收该项为 Ch24 已整合、独立 POST 通过。本回执不签整日、不复现实验、不改变候选日期或机构覆盖状态。
