# 2024-09-13 Daily 原始来源与定点筛选

[日报正本](../../13/README.md)的窗口为北京时间 2024-09-12。只处理本窗口和有明确主题关联的材料。

## arXiv 原榜与时间

原公布周期以当年的 [arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)为准。美东周三的 20:00 折为北京时间 09-12 08:00。同期 [09-12 00:02:17Z 快照](https://web.archive.org/web/20240912000217id_/https://arxiv.org/list/cs/new)仍为 Wednesday 11 September，说明快照刷新不能单独等同公告规则时间。随后四份原站回放内页均为 Thursday 12 September，第一份内页完整 322 New、52 Cross、238 Replacement，从主表 `item1` 至 `item612`。

| 入口 | 捕获和角色 |
| --- | --- |
| [20240912020100](https://web.archive.org/web/20240912020100id_/https://arxiv.org/list/cs/new) | 实际原榜。 |
| [20240912040016](https://web.archive.org/web/20240912040016id_/https://arxiv.org/list/cs/new) | 相同榜、相同字节。 |
| [20240912111034](https://web.archive.org/web/20240912111034id_/https://arxiv.org/list/cs/new) | 相同榜、相同字节。 |
| [20240912150201](https://web.archive.org/web/20240912150201id_/https://arxiv.org/list/cs/new) | 相同榜、相同字节。 |

原站体 1,783,930 bytes，SHA-256 `c28a3c68238efa07b86b918830fa06e5b6da4144502d4b7c643cf5c8c84a4801`。按来源清单的 12 个相关分类做模型、训练、推理、并行、表示、视频、语音、Agent/RAG 与防御测试主题筛选，用关键词构成 100 New、18 Cross、70 Replacement 的发现线索，再读有关材料的完整题摘、明确纠错标记和较早公开线索。目录宽榜只用于定位，当前没有把 612 条当逐篇深审队列。

## 机构事件日期

- OpenAI 的当期 [SDK GitHub release](https://github.com/openai/openai-python/releases/tag/v1.45.0)、[公司公告](https://twitter.com/OpenAI/status/1834278217626317026)及[开发者滚动开放](https://twitter.com/OpenAIDevs/status/1834278699388338427)分别有 2024-09-12 的 17:07:42Z、17:09:40Z、17:11:35Z，全部属北京时间 09-13。组织 [o1 系列页面](https://openai.com/es-ES/o1/)的博客卡写 10:00 类本地时钟；当前 RSS 指定 GMT 的同钟点不构成独立的预先公开事实。原 [发布期 System Card](https://web.archive.org/web/20240912185212id_/https://openai.com/index/openai-o1-system-card/)第一次查得的可读回放是 18:52:12Z，页面所指 09-12 的发布评估与当前形式不同。相关研究由下一日按明确公开角色处理。
- [Google NotebookLM Audio Overviews 原文](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)的 JSON-LD `datePublished` 和 `article:published_time` 字段均为 `2024-09-11T16:00:00+00:00`，恰为本窗起点。原文图片、数据处理说明和产品限制只用于该输出路径。后世页面修改字段不移动原日期。
- 混元整源及已有同身份停点按约定维持。涉及攻击、绕过、受限生物及其他范围外材料只核已在榜上的身份与排除，不读取可操作内容。


### 日源定点停止

- [Anthropic Research](https://www.anthropic.com/research)、API 日志与 [当期新闻目录](https://web.archive.org/web/20240912123001id_/https://www.anthropic.com/news)只支持 Enterprise 和 Workspaces 此时已存在。Workspaces 的 09-10 事后日期标签和前日两个快照不能精确到北京时间一日，归属保留。
- Google [DeepMind 博客](https://deepmind.google/blog/advances-in-robot-dexterity/)的 `article:published_time` 为 `2024-09-12T00:00:00+00:00`；其 [ALOHA Unleashed 原 PDF](https://aloha-unleashed.github.io/assets/aloha_unleashed.pdf) 6,429,428 bytes，DemoStart 是前日 arXiv 原榜的已有论文。先前所见 [DataGemma 正文](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm/)公开元数据 `2024-09-12T13:00:00+00:00`；[9 月 12 日技术稿 PDF](https://docs.datacommons.org/papers/DataGemma-FullPaper.pdf) 2,548,202 bytes，当前博客短链跳到较晚 arXiv 版本，不混为先后同一个工件。DeepMind Publications p4、Google Research 2024、Gemini API 日志各止于目标日期/主题；缺 Google Research 当日可复查活动列。
- [Meta AI Blog p10](https://ai.meta.com/blog/?page=10) 08-29→09-18， [历史 FAIR 切片](https://web.archive.org/web/20240901044154id_/https://ai.meta.com/research/)只至 09-01；工程冷却项目实际字段跨到 09-11 BJT，且 HVAC 不改变 AI 训练系统机制。
- [Qwen2-VL 精确项目 README](https://github.com/QwenLM/Qwen3-VL/commit/264995.patch)公开项目上下文、[vLLM 精确发布元数据](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.6.1)支持同日包交付。较早两个 README 差分之一只把 `--index-url` 改为 `--extra-index-url`，另一次才从 fork 切到正式 v0.6.1 兼容路径。vLLM 其余 release 机制由对应周期另行处理。同日的 [DeepSeek-V2.5 工件历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)没有新的独立权重或 tokenizer 事件。
- [CogVideo #272 REST](https://api.github.com/repos/zai-org/CogVideo/pulls/272)、[#275 REST](https://api.github.com/repos/zai-org/CogVideo/pulls/275)、[#280 REST](https://api.github.com/repos/zai-org/CogVideo/pulls/280)实际字段与 exact patch 对读，分别在 02:12:13/20、06:51:40/08:59:08、14:26:35/42 UTC 开/合。#272 patch 1/3 证明旧 authored 的 b43951a 当窗已公开，未补造早期公开推送。#280 复合已知 padding、颜色及抽帧问题；旧事件沿首公开记录，不能重复计数。[智谱当日消息](https://www.zhipuai.cn/en/news/69) `2024-09-12T03:12:35.399Z`，展会基座与产品升级没有本窗独立工程机制工件。
- Seed 2024 英文 API 论文 0/20/40/60 页为 19/18/10/0，列目标 52；博客首 2 条，其后空，列 31。前后原页明细有限。[Seed-Music 的原公布榜](https://web.archive.org/web/20240917102717id_/https://arxiv.org/list/cs.SD/new#item2)已证 09-17，不将 09-13 机构目录字段当首次技术正文。Kimi 平台当期只见月度 `$web_search` 信号，具名月窗没有带时独立工件。ERNIE release 历史和 MiniMax 中英文新闻停在近邻／较晚公开段；MiniMax [Video-01 首告](https://www.minimax.io/news/video-01)属 08-31。


## 版本与范围筛选的代表项

| 原榜身份 | 实际判断 |
| --- | --- |
| [New #269 弱到强解释和讨论 2409.07335v1](https://arxiv.org/html/2409.07335v1) | Algorithm 1 提出解释和讨论，但 Tables 2–3 比的是既见的 confidence loss、bootstrapping、生成微调及对应显著性。没有分开证明解释、讨论和标签各自增量，复核后关闭。 |
| [R453 2403.17372](https://arxiv.org/abs/2403.17372) | 原榜明示因实质方法错误撤回，只保排除身份。 |
| [R496 BiLD v2](https://arxiv.org/html/2406.13555v2) | 与 v1 逐读局部公式，softmax 的求和上下限从颠倒排版改成 1 到 k(k−1)/2，Pairwise logits difference 的候选人口、生成方向、证据图表不变，保纠错记录而不重记贡献。 |
| [R509 VLMEvalKit v2](https://arxiv.org/html/2407.11691v2) | 新 Appendix A 汇总受支持数据集与评价条件；若要主张本窗运行接口或模型评分发生实质变化，须有旧新工件证明。现有材料只支持更完整的目录说明。 |
| [R518 ScaleLLM v2](https://arxiv.org/html/2408.00008v2) | 链到托管模型、统一 concurrent requests 文案与引文；性能曲线的请求定义和实测值没有重测。 |
| [R528 Show-o v3](https://arxiv.org/html/2408.12528v3) | v2 已有 §4.5/Table 4 三组消融，以及旧 Fig.11 OCR 与计数反例（v3 Fig.12）。v3 §4.4 Eq.12 与 Appendix A 明写已有离散 corruption、confidence remask 和 CFG 路径的推导/接口，没有独立新机制、失效或可用实验。保版本说明。 |
| [R543 LongGenBench v3](https://arxiv.org/html/2409.02076v3) | v2→v3 保原量尺和任务、主要改项目名和措辞，原榜另有 admin text overlap 提示；不在本窗从其推新实验、首公开或结论。 |
| [R544 LOCO Edit v2](https://arxiv.org/html/2409.02374v2) | 相邻正文把旧局部 posterior mean/Jacobian 论证、同时工作和样图解释展开。Figure 8 是方向样图，核心单步编辑、GPM 和模型设置已见 v1；未证出新控制条件或可比量尺。 |

- 代表性 New 关闭。#30 [多模态 scaling 假说](https://arxiv.org/html/2409.06754v1)提出按 token 物理压缩重加权，引用文本观测但未给跨模态训练隔离对照，无法用于规模预测。#85 [Representation Tuning](https://arxiv.org/html/2409.06927v1) 有与仅 token 监督的真对照，但表 1–2 的开放探针各约 20，裁判代理、测试题和同一安全训练模型耦合，结论不足以证明长期可辨的诚实行为约束。常规和风险案例分开，保安全边界不纳入机制。
- 定点 exact Replacement 关闭。R441 MathGenie v2 主要补 Acknowledgement；R442 指令生成材料 v3 正文/指标相邻，概念没有新增。R438 ChartX v2 有更好图例与 pipeline 说明，Tables 1–5 没有新增模型输入、数据人口或主要性能列。R529／533 的语音图检索按两个题目和重复注记检查，相邻表述调整、旧划分与指标不构成新证据。R550 手写生成 v2 与 v1 提取的 162 段无变，R569 异构数据问答 v2 的同一检索法 71 段未变。R598 SoftCVI v2 限传统贝叶斯小问题和 ELBO 对照，未支撑项目现有模型训练的采样或总成本变化。

- R536 mixture of domain experts v2 的 61 段有 59 段逐字相同，另两段改发布链接及行文，路由和基准的分账沿用前稿。R549 两个 HTML 缺正文后实际读取精确 v1/v2 PDF，旧版已给 transformer／diffusion 的同族控制和预训练 VAE 消融。新版版面及部分图注改变，尚未从同身份对照分离稳定的新设计量尺，本窗保该取件身份。
