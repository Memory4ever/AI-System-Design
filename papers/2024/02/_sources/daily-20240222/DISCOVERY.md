# 发现记录 — 2024-02-22 Daily

- 本日重新加载任务入口与 ROADMAP，未见已有日报。接力 `ASD-DAILY-2024-0102-RELAY`，来源日 2024-02-21 北京时间（UTC 02-20 16:00～02-21 16:00，末端不含）。核查时点 2026-12-03T13:30:39+08:00。混元保持暂停，无 Catchup。

## 同期原榜

CDX 提供回放定位。`20240221053409id_`、`20240221030321id_` 和普通 `20240221054712` 回放用 curl 均为 TLS 错误，不当作档案缺失。[20240221031250id_ 实际响应](https://web.archive.org/web/20240221031250id_/https://arxiv.org/list/cs/new) HTTP 200，CDX digest `QBLFXGCWL7ESQECYPRMI435XBNA5YLBH`，回放 SHA-256 `c3786eb112f8037382e48e7e68d15255e57703c9fd78e327aba898b9f5371a61`。响应 `memento-datetime=Wed, 21 Feb 2024 03:12:50 GMT`、源 `date=03:12:51 GMT`，H1 `Computer Science`，H2 `New submissions`；三段都标 `Wed, 21 Feb 24`，New/Cross/Replace 404/51/293，单页 1–748。[同期官方日历与发号](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md#L10-L43)未列 2 月 19 日为 arXiv 假日，不用联邦假日覆盖原档证据。

[登记补检](https://api.datacite.org/dois?query=registered%3A%5B2024-02-20T16%3A00%3A00.000Z%20TO%202024-02-21T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5) 第一页 `total=877,totalPages=176`，首条 2402.12884；只作口径对照。另执行同登记窗 AND `(titles.title:"language model" OR titles.title:"multimodal" OR titles.title:"speculative decoding" OR titles.title:"GPU" OR titles.title:"diffusion model")`、`page[size]=30`，得到 23 条、单页，没有把所有 877 新登记展开。回到 cs 榜按 LLM、VLM、低位推理、GPU、后训练、扩散等同义标题补检，首批完整题摘：

| 论文 | 处理与判断 |
| --- | --- |
| [2402.12566v1 GenAudit](https://arxiv.org/abs/2402.12566v1) | 拟入选：有参考文档不使生成文本自动忠实 → 证据引用与针对不受支持声明的建议改写合并进审阅路径 → 需核支持、纠错和误报是否被人工验证，避免将提供片段等价为事实正确。v1 提交 02-19 21:45:55Z，登记 02-21 03:07:14Z，新榜确立本窗。 |
| [2402.13212v1 Soft-SC](https://arxiv.org/abs/2402.13212v1) | 拟入选：动作空间稀疏时，精确多数票很难形成 → 比较连续模型似然的选择与离散投票 → 核同样采样预算与交互步成本、概率校准与成败范围。v1 提交 02-20 18:22:38Z，登记 02-21 03:22:32Z，在本窗 New。 |
| [2402.12501v1 Self-Filter](https://arxiv.org/abs/2402.12501v1) | 拟入选：VLM 指令训练预算与评估泄露风险 → 使用联合训练的难度打分器筛本模型训练数据 → 核筛选成本、数据规模与下游题集的实际控制。v1 提交 02-19 20:08:48Z，登记 02-21 03:05:41Z，在本窗 New。 |
| [2402.12451v1](https://arxiv.org/abs/2402.12451v1) 等 | 代表排除待非作者抽核：多模态 LLM 方法和评测的综述只作入口；没有因题名涉及 VLM 而当贡献。注册查询的 2402.12544 是数值相对论波形中对应不同项的“multimodal”，不是多模态 LLM 数据。其他明确范围外/暂停类不追正文。 |

## 官方技术披露首批

1. **Gemma 拟入选。** [官方发布](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-open-models/)明确 02-21，并链接当日版本的 [作者技术报告](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf)（封面 2024-02-21）。报告 Table 1 的 2B MQA（1 个 KV head）对 7B MHA（16 个），配合 Training Infrastructure 的 2B 全数据复制与 7B Pod 内模型分片，以及跨 Pod 归约，给同一模型族内的执行与产品约束分工。拟审科学增量是选择不同 KV 和并行配置的证据边界，不能从两个同时变化的模型量化 MQA 的独立质量或速度增益，也不以作者未列出的 ablation 补数。Books 比较点先指 `MODEL-MULTI-HEAD-ATTENTION`；权重、发布稿、技术报告去重为同一模型家族。
2. **Gboard DP 生产披露拟入选。** [Google Research 2024-02-21 原文](https://research.google/blog/advances-in-private-training-for-production-on-device-language-models/)在 “Towards stronger DP guarantees” 披露新生产配置；不是把 [2023 论文](https://arxiv.org/abs/2305.18465) 或 [矩阵分解 DP 算法原论文](https://arxiv.org/abs/2306.08153)移到本日。原来要在 DP 噪声、效用与每轮客户端之间选择 → 文章区分大人口大量聚合与西班牙较小人口更换会计机制的两个条件 → 待核该生产经验能否改变参与频率/隐私预算/效用分配，数值不外推到大语言模型服务或所有联邦人口。
3. **OpenAI 已知服务异常，机制归因窗外。** [官方状态页](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1)首次 `published_at=2024-02-20T23:40:22.187Z`，对应北京 02-21；本窗有调查、确认、监测更新，但处置和归因分开。核到 kernel 错误归因所在 [write-up](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1/write-up) 关联的发布时间为 `2024-02-22T01:02:13.461Z`，不回填本窗的现象公告作机制证据。代表排除：[另一条全模型故障](https://status.openai.com/incidents/01JMYB7D1EGX7QFK263D2F26FJ)原文明确是 2023 年同月日，不混为同事件。
4. **Meta 水印研究当窗日期暂隔离。** Meta [目录档](https://ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/)标 02-21；指向的 [arXiv 稿](https://arxiv.org/abs/2402.14904)最早提交字段是 02-22 18:55:22Z。目录及作者页不能证明 02-21 同一全文已开放。需同期作者原稿、存档或有日期的实质官方正式披露；若核到只取合法数据溯源评测，不提供规避方法。

本日组首轮按 `"February 21, 2024"` / `"2024-02-21"` 与训练、模型/多模态、系统主题查官方域，近邻上限 02-24，止于返回首批及上述精确原件。尚未逐组完成其他每日机构和按需触发核查；不宣称全部来源覆盖。续点：正式独立校准、补查 Cross/Replace，兼顾 Gemma/DP 论文与发布事件 de-dup，日级 §4/§6 尚未完成。

## 作者续跑：同日榜及校准停点

- 主会话补齐共享 [06:28:20 UTC 同日回放](https://web.archive.org/web/20240221062820id_/https://arxiv.org/list/cs/new)，文件 `20240221-20240221062820.html`，SHA-256 `5a0e4737782e251b6cec0b4f9b5d24dcf16a3d745628d4d96c56c6df3d88f1ba`，三段均 02-21、单页 1–748。与早回放主体同一批，不增加批次或候选；后续抽样优先使用已补齐共享文件。

- 原回放正文已重核 SHA-256 与上文一致；Self-Filter #36、GenAudit #71、Soft-SC #380 均在 New（编号是榜内条目）。按语言/多模态模型、注意力、扩散、GPU、量化、检索、Agent 做三段标题补检；逐项判断只限下列高信号样本，不把 748 个 ID 定义为逐篇队列。OpenReview 精确 [3EWTEy9MTM](https://openreview.net/forum?id=3EWTEy9MTM) 页面挑战，notes/edits API HTTP 403；该失败不证明没有更早公开稿。
- 读榜内完整题摘，**下一批拟准入、待定点去重及非作者校准**：[#16 EBFT](https://arxiv.org/abs/2402.12419v1)（固定稀疏形状后逐 block 重建，核资源与精度对照）；[#28 Artifacts or Abduction](https://arxiv.org/abs/2402.12483v1)（choices-only 反事实检验评估归因）；[#70 Confidence Matters](https://arxiv.org/abs/2402.12563v1)（置信条件影响自纠正反侧）；[#134 Tree-Planted Transformers](https://arxiv.org/abs/2402.12691v1)（小 treebank 监督入注意力再迁移，核直接监督与规模边界）；[#165 Model Composition](https://arxiv.org/abs/2402.12750v1)（模块复用与背骨参数合并是否替代联合训练）；[#214 MoELoRA](https://arxiv.org/abs/2402.12851v1)（对比式专家分化，核同预算与 router 反侧）；[#227 CoT serial expressiveness](https://arxiv.org/abs/2402.12875v1)（低深度及有限精度假设下的串行表达力，先核 ICLR 早稿）；[#258 GumbelSoft](https://arxiv.org/abs/2402.12948v1)（只核合法水印加入后多样性/可检性取舍，不展开规避）；[#297 Learning to Check](https://arxiv.org/abs/2402.13035v1)（构建检查数据并训练，核与额外教师/数据的分账）；[#310 GLAN](https://arxiv.org/abs/2402.13064v1)（分类/课程分解接合成数据而非以既有指令为种子）；[#378 Bayesian Reward Models](https://arxiv.org/abs/2402.13210v1)（偏好分数与不确定性分离，核 best-of-n 的适用边界）；[#381 Softmax Probabilities](https://arxiv.org/abs/2402.13213v1)（窄条件下的答题置信与拒答，检查弱模型反侧）。这些是并列候选线索，不把尚未校准者计为 evidence complete。
- 代表排除补样：[#22](https://arxiv.org/abs/2402.12451v1)为领域综述，当前题摘无针对比较偏差的新证据；[#19 Tables as Images](https://arxiv.org/abs/2402.12424v1)是有意义的评测条件对照，先定点核是否具体改变跨模态 representation 结论，不因应用表名提前排除。#264 等有安全信号只请复核防御范围和设计边界，不保留攻击/复现程序；明确 AI for Science 仍暂缓。
- Cross #454 是音频 LM 综述；不把跨列当作新事件。Replacements 定点恢复 `2308.12032`、`2402.11756`、`2402.12030`、`2402.12065` 的当次版本和实际 diff；榜只证 replacement 批，尤其后两项 [v2](https://arxiv.org/abs/2402.12030v2) / [v2](https://arxiv.org/abs/2402.12065v2) 提交记录并不单独证明实质改动。需保留旧候选的原归属。

## 两个修订与一个首发复验

- **WKVQuant v2 #741**：对 [v1 PDF](https://arxiv.org/pdf/2402.12065v1)（SHA-256 `7573fcf7d2766939aed1e8230d25d9857db66056e4f74ab5e1fe3b815e7dacec`）和 [v2 PDF](https://arxiv.org/pdf/2402.12065v2)（`ca4ac41a706bdafc98e96798cbfb8c2c22f8737077036c7bcdca3b2fd38d9ad1`）逐页提取：各 13 页，仅两处机构名拼写和页边版本/日期变化，没有影响量化方法或实验的文本变化。不重复入选，首发仍由 02-21 草稿处理。
- **ULD v2 #740**：两份 [v1 PDF](https://arxiv.org/pdf/2402.12030v1)（`fb0587ec3509931501124f6e2df4153d4afe682faca22613bb73acaba13b4c29`）与 [v2 PDF](https://arxiv.org/pdf/2402.12030v2)（`cae3242060a3676d75bbbbd580789fef1ede6d88d17c5a023661f1fd5dca7568`）均 18 页。排除跨页重流后，方法公式、实验描述、评价数字未见可抽取文字层实变；可见差异为作者连字符、资源集合链接、致谢及排版。暂不重复入选，复核者可抽看 §3–4 与图表有无文本提取遗漏；首发仍由 02-21 草稿处理。
- **VideoPrism v1 #382**：两个同日快照均定位 New；[原文 v1](https://arxiv.org/abs/2402.13217v1)正文有语义对比训练再视频掩码蒸馏的实际机制，需核新增训练损失及数据的贡献差额；现加为拟入选。窗外机构博客不改变论文首发归属。[作者仓库 Updates](https://github.com/google-deepmind/videoprism#updates)独立注明编码器权重是 2025-06-03 公开，后来公开模型也不等于论文模型。

## 02-22 原始来源与修订续查

- **Google**：[Google Research 月档](https://research.google/blog/2024/02/)共七条，目标日期标签只有 Gboard 正文；核完整个 2 月月档止。DeepMind [Publications 第 6 页](https://deepmind.google/research/publications/page/6/)按日期从 02-26 到 01-17，无标 02-21 的目录项；目录自称精选，已回到同日 Gemma 发布原文与精确归属的 VideoPrism v1，不用目录空白否定两项。Google Research [Publications 目录](https://research.google/pubs/)提供年份与主题，不是逐日发布记录；仅用具体线索回源，不遍历 2024 年目录。
- **Qwen**：[官方旧博客第 8 页](https://qwenlm.github.io/blog/page/8/)在同一个有序列表覆盖本窗，相邻为 03-28 MoE 与 02-04 Qwen1.5；该页读至页尾，无 02-21 发布条目。另查[早版发布原文](https://qwenlm.github.io/blog/qwen1.5/)，不将后来扩成员的描述回填。公开 GitHub Releases 接口查询 HTTP 403；仅用博客目录收口注册入口，不用 403 或邻近新闻证明所有 artifact 无发布。
- **Cherry v4（Replace #553）**：[官方版本史](https://arxiv.org/abs/2308.12032v4)的 v4 提交 02-20 02:26:47Z，当窗归属取同日 Replace；精确 [v3 PDF](https://arxiv.org/pdf/2308.12032v3) `1e4ef750631cb2d605a55942d311c493011d09f132dcdfc21de062f4dd4f1ed3`、[v4 PDF](https://arxiv.org/pdf/2308.12032v4) `d6cb44de1ae02e9547e990bbb6aaa668e67f4449f04acfd592dd06dfa39adc0c`。v3 已有 IFD 及 Alpaca/WizardLM 结果；v4 §4.3/Table 2 新增 LLaMA2 7B/13B 的基座直接打分对照，含 7B 分项降幅，属影响适用边界的实质修订，拟纳入并定点深入，不重复评分。
- **MARS v2（Replace #730）**：[v1 PDF](https://arxiv.org/pdf/2402.11756v1) `8ff38421e36b7b8d9bffb2198ad7ba21da17d5ce54728d91a23af467a67858c2`、[v2 PDF](https://arxiv.org/pdf/2402.11756v2) `54ec1c65dfcb5799d92f198f4313af1959f9056332ec2b749264ce49206ef70f` 均 15 页，逐页提取再核变化仅是致谢/脚注、图文重流，不改变有据可见的评价或方法。作者判断不重入，留抽看图表。v1 见前一实际源日原榜 New #428，另按 02-21 Daily 的当日入口做准入，不能将 v2 回填为首发。

## 机构原件与当窗复算

- **OpenAI：** [当窗 Research 原样回放](https://web.archive.org/web/20240221065126id_/https://openai.com/research)实际 HTTP 200；`memento-datetime` 和源 `date` 同为 02-21 06:51:26Z，正文 SHA-256 `93d2c2f142c9563d51a958181b7bc6cd57d49bd70e4ea49d51d32f661fc06084`。读取 Research Papers 列表，首项是 [Sora 作者报告](https://openai.com/index/video-generation-models-as-world-simulators/) 02-15，不列本日新增。[官方 News RSS](https://openai.com/news/rss.xml) 解析 1,441 个 item 的 `pubDate`，按 `2024-02-20T16:00:00Z ≤ t < 2024-02-21T16:00:00Z` 命中 0，底件 SHA-256 `da4ef53a468877ef3cdb5089e7bcf87bb97448cbc3490a59a2d7bf692d94b8b1`。当日唯一已识别事故首报无技术归因，已与次日 write-up 分开；不把 RSS 用于排除事故页。
- **Anthropic：** 实取 [02-10 05:47:36Z Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research) 与 [03-02 12:29:48Z Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)，各 28 个唯一 `publishedOn`，两份最新字段皆为 01-14 22:10Z。当前 [Research](https://www.anthropic.com/research) 和 [News 分类](https://www.anthropic.com/news?subjects=alignment)当日主题定点没有可核具名论文；[Claude 3 正文](https://www.anthropic.com/news/claude-3-family)实际 03-04。快照只证明自身可见项，不排除临时或独立站发布；能获取同期 News 技术切片或具名当窗正文即复开。
- **Kimi / DeepSeek：** [Kimi 早期产品站回放](https://web.archive.org/web/20240220134923id_/https://kimi.moonshot.cn/) HTTP 200，采集是北京 02-20 21:49，非当窗发布证据；产品入口未列技术研究史。[平台博客](https://platform.kimi.com/blog)、[更新记录](https://platform.kimi.com/blog/posts/changelog)与[官方组织](https://github.com/MoonshotAI)当日技术关键词未恢复当窗带日期原文。[DeepSeek 02-22 主站回放](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)同样是项目入口，而非历史研究索引；[DeepSeekMath v1](https://arxiv.org/abs/2402.03300v1)与 [DeepSeek LLM v1](https://arxiv.org/abs/2401.02954v1)均非本窗首发。各自的同期技术索引、带实际公开时间的模型版本或公开原稿是复开条件。
- **Seed：** 重新从[公开论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)取 `x-tt-locale: US` 的 0/20/40 三页，实返 19/18/10，终页 `has_more=false`，声明总数 52。按 47 个唯一 `ArticleID` 的 `ArticleMeta.PublishDate` 毫秒字段换北京时间，本窗 0；夹在 ID 28 的 01-19 与 ID 21 的 02-23 中间。这是机构目录字段，不是论文首公开时间。CN 同三页无论文实体；`article_type=2` 博客 US 到 token 20、CN 到 token 40 均达终页，各实返两条，均为 10 月或 12 月。尚未返回的实体和站外独立发布未覆盖；如有实体补齐或具名当窗正文，定点复查，不把 `total` 当实读条数。
- **Baidu / MiniMax：** 实读[千帆产品更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)的「2024 年 2 月」完整段，日期只有 02-01、02-02、02-05、02-27、02-28；[ERNIE 研究页](https://ernie.baidu.com/zh/research/)未提供同期目录、[仓库 Releases](https://github.com/PaddlePaddle/ERNIE/releases)可见发布属 ERNIE 4.5。两者没有填上早期技术披露缺口。MiniMax [中文官网 API 第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh) 200，`hasMore=false`，5 个实体最早 `2024-10-23T09:11:47.380Z`；现有技术博客目录及当窗定点未恢复同日材料。复开分别需要 ERNIE 原技术博客/论文历史切片，或 MiniMax 同期本人技术目录/具名正文。
- **Z.ai：** [Research](https://www.zhipuai.cn/zh/research)实际 HTTP 200，当前 SSR 可见研究卡为后来材料；按目标窗查询 Wayback availability，最近返回 2026-06-28 18:06:38Z，不能当 2024 的覆盖。[官方发布说明](https://docs.z.ai/release-notes/new-released)主题不及本窗；回查 [ChatGLM3 作者仓](https://github.com/zai-org/ChatGLM3) 与 [ChatGLM 系列报告 v1](https://arxiv.org/abs/2406.12793v1)，可见项目和系列报告均非 02-21 首公开。只有同期 Research 可读切片或具名同日公开技术正文才能关闭史档缺口。

## CoT #227 首公开去重

- [精确 OpenReview 论坛原样回放](https://web.archive.org/web/20240421215836id_/https://openreview.net/forum?id=3EWTEy9MTM) HTTP 200，SHA-256 `cbb14772271a942445bc871900b28c202bd91fb068e1173323ce54f1c0644019`。页面显示 `since 13 Oct 2023`，嵌入主 note `readers=["everyone"]`、`odate=1697213872796`（2023-10-13 16:17:52.796Z），页面 `Published: 16 Jan 2024` 对应 `pdate=1705411045600`（2024-01-16 13:17:25.600Z）。同标题、同作者、同 ICLR Submission 8645，[本窗 arXiv v1](https://arxiv.org/abs/2402.12875v1)是后续公开载体，不能按首次贡献计。
- [05-03 存档 PDF](https://web.archive.org/web/20240503181719id_/https://openreview.net/pdf?id=3EWTEy9MTM)与 [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2024/file/3309b4112c9f04a993f2bbdd0274bba1-Paper-Conference.pdf)同 SHA-256 `c7e77c7faf906db529555d24a630c7e6c957bff329d2c393547cc489a436f72e`（33 页）；[arXiv v1 PDF](https://arxiv.org/pdf/2402.12875v1)为 `b7aee9cd9166f29171ed3ddef425e69c3d47487af3ae8a013b1ffb2296875be5`（37 页）。定点核 §3 Theorem 3.3/3.5 及 §4 的 S5、C7 评测，两版共享核心技术主张；不能用后来相同的正式稿下结论说 2023-10 的 PDF 每处相同。作者暂不准入；仅当论坛可取本窗前的原版本，并能定位本窗新增的定理、假设、证明或实验边界时才重开。原有其他候选日期不变。

## 第二批准入原件

- 对当窗 06:28:20Z 原榜复读下列完整题摘，并逐一回到实际 HTTP 200 的 arXiv v1 页面确认身份和提交记录：New #16 EBFT、#19 Tables as Images?、#28 Artifacts or Abduction、#70 Confidence Matters、#134 Tree-Planted Transformers、#165 Model Composition、#214 MoELoRA、#258 GumbelSoft、#297 Learning to Check、#310 GLAN、#378 Bayesian Reward Models、#381 Softmax Probabilities。未用提交日当公布日；具体贡献和暂定评分写入 §3，不作独立校准通过。后出的可见版本先不替换本窗 v1。
- #16 不是新实现事件：[作者仓库早期 `45e779fc` 快照](https://github.com/sunggo/EBFT/tree/45e779fc5205a9e761573e10939de9d2eec84d4a)的早期 README 仅有稀疏微调接口示例，实际 [`lib/finetune.py`](https://github.com/sunggo/EBFT/blob/45e779fc5205a9e761573e10939de9d2eec84d4a/lib/finetune.py)已有逐层重建前向、重建损失与参数更新；公开事件索引显示该仓 main 于 02-17 10:33:50Z、10:34:28Z 有 PushEvent，匹配两次 README 历史。区别是本窗作者稿以资源、精度和稀疏配置正式对比，不把已出现的核心实现当当天新品，也不反移论文证据日期。
- #19 [v1 §4 的 RQ1/RQ3](https://arxiv.org/html/2402.12424v1#S4)是实际输入表示比较而非表格应用本身；含视觉行标识的收益随模型变，先作有条件的比较候选，后续核固定条件。#165 [作者仓库](https://github.com/THUNLP-MT/ModelCompose)创建字段 02-19，按窗末查询其公开 commit 返回空、定点事件索引未恢复本窗前正文，不把创建日当公开；#214 与早稿同名 [2310.18339v1](https://arxiv.org/abs/2310.18339v1)为不同作者和目标，不将「LoRA 加专家」算本作新增，拟核对比式专家分化。#310 [Microsoft Research 同文目录](https://www.microsoft.com/en-us/research/publication/synthetic-data-almost-from-scratch-generalized-instruction-tuning-for-language-models/)只标月，OpenReview `rcch4UsMBi` 未恢复更早公开原件，按原榜归属、不是另一个事件。
- 安全边界：#258 只评有权部署的水印检测与输出多样性的对照，必须核误报和质量；不包含规避或攻击操作。Meta 具名论文 [04-21 03:03:41Z 目录原样回放](https://web.archive.org/web/20240421030341id_/https://ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/)实取 HTTP 200 可见 02-21 目录标签，但快照晚于本窗、未证明 02-21 的公开正文或独立披露；暂隔离，不计候选。

## Replace 定点再筛

对共享原榜按 LLM、Transformer、扩散、量化、GPU、RAG 与多模态等主题筛 Cross/Replace，67 个标题信号，范围外与综述不扩全文；仅对具名高信号追当前精确版本及其直接父版。

- #614 [2311.09766 v2](https://arxiv.org/pdf/2311.09766v2) / [v3](https://arxiv.org/pdf/2311.09766v3) 各 13 页，逐页文字差异只有版本页眉及作者单位、换行；不重复候选。#746 [2402.12208 v1](https://arxiv.org/pdf/2402.12208v1) / [v2](https://arxiv.org/pdf/2402.12208v2) 各 11 页，正文差异为仓库链接换地址，未证该链接变化同时首公开代码或权重；论文不重复计。只在取得可归属本窗的独立 artifact 或实际内容变化时重开对应项。
- #634 Clockwork Diffusion 的大 PDF 直取超时，换成实际 [v1 HTML](https://arxiv.org/html/2312.08128v1) / [v2 HTML](https://arxiv.org/html/2312.08128v2) 均 200。各 51 个带 ID 的 section、12 个表，按 ID 比较节标题、正文段和图表容器文本未见 diff；不据 PDF 传输失败宣布受阻，也不将 HTML 文字相同扩到图像像素。暂不重复纳入，独立抽核可优先 §4 机制和 §5.4 消融。
- #637 [Dynamic Retrieval-Augmented Generation v2](https://arxiv.org/pdf/2312.08976v2) 与 [v1](https://arxiv.org/pdf/2312.08976v1) 已精确取得。v1 已有将实体候选接到生成过程的主张和三类数据；v2 §4.2/§4.5 将相同模型大小及过滤方法下的比较拆开，并补训练 embedder 的消融。是否构成归因边界的实质修订，须再对照 v1 §5.3–5.6 的分母和过滤设置；不把题名更换算新方法，不展开执行样例。#530、#668、#676、#713 精确父/子版均已下载并提取，实见正文变化，暂不能一律视为编辑；下一步逐项定位实际方法/结果变化，按重要性取舍。

## 首批准入送审

作者交接，供非作者独立校准，不代正式证据、Books 采用或 §6。窗口是 2024-02-21 BJT，UTC 左闭右开 `[02-20 16:00, 02-21 16:00)`。复算[共享原榜实际正文](https://web.archive.org/web/20240221062820id_/https://arxiv.org/list/cs/new) SHA-256 `5a0e4737782e251b6cec0b4f9b5d24dcf16a3d745628d4d96c56c6df3d88f1ba`，三段实际均 Wed, 21 Feb 24，404/51/293 项，1–748。首批的精确 PDF/HTML 与两条作者发布页已实取，临时底件在 `/private/tmp/asd-nash0222/`；arXiv New 逐一读榜上原题摘、与确版题名/版本对位。以下是作者侧准入主张，不更动已有归属。

| 身份与位置 | 拟准入的具体增量和复核止点 |
| --- | --- |
| [Gemma 同日发布](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-open-models/)，[02-21 技术报告 pp.2–3](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf#page=2) | 发布页 `article:published_time=2024-02-21`，直接链 17 页原报告，SHA `f8910d5657c8b26d8e3ce98ddbfe798d6f96be236b1e9598cad65736f5578a18`。拟入同一模型家族：原报告把不同规模下的 query/KV head 配置和训练拓扑分开；2B 8/1、7B 16/16，不是用同档 MHA/MQA 做独立消融。报告、发布及当时模型配置不当三项；优先对 `MODEL-MULTI-HEAD-ATTENTION` 与训练并行责任取舍。 |
| [Gboard 02-21 生产差分隐私披露](https://research.google/blog/advances-in-private-training-for-production-on-device-language-models/) | 拟入同日生产披露，不重计 2023 联邦论文或算法首发。原文分开较大人口同时改变聚合规模、会计与参与控制，以及西班牙配置在不增加每轮设备量时改聚合算法的例子。只核 `δ=10^-10` 的作者会计与独立实际效用口径；ε 不是泄露率，SecAgg 不是同一保证，也非中央 LLM 推理结论。比较 `PLATFORM-SECURITY`，不写生产配方。 |
| N36 [Self-Filter v1 §§3–5](https://arxiv.org/html/2402.12501v1#S3.SS2) | 拟入共训 VLM 与难度打分器后再筛指令的两阶段取舍。用原作者随机/全量对照核数据选择和多样性，约 15% 只指最终训练子集，不是总训练成本 15%；对 `TRAIN-DATA`，保预提特征和首阶段费用。 |
| N71 [GenAudit v1 §§3–5](https://arxiv.org/html/2402.12566v1#S3) | 拟入把参考证据定位与有/无支持的审查、建议改写分成可审信号。人工确认范围与检测/引用指标必须分读；只保普通文本聚合和误报/漏报，不取医疗、金融等专域样例，不授事实真值或自动发布。先对 `AGENT-RAG` / `PLATFORM-EVALUATION-SYSTEM` 的核验证据职责。 |
| N380 [Soft Self-Consistency v1 §2–3/Table 1](https://arxiv.org/html/2402.13212v1#S2) | 拟入稀疏候选上连续选择分数与原精确票数的同样本数对照；仅 WebShop 与良性模拟聚合，不取 shell 或通用执行。固定样本数不等 token、真实开销、同等质量或成功概率；比较 `AGENT-PLANNING` 的选择与结果验证分工。 |
| N382 [VideoPrism v1 §2.3/§3.5](https://arxiv.org/html/2402.13217v1#S2.SS3) | 拟入两阶段视频语义/运动编码及受限的局部、全局蒸馏和 token shuffling 对照。App. I/Table 21 去全局蒸馏时 SSv2 可升而 K400 降，不能用平均代全分项；大数据与分阶段训练联合变化另计。不取 AI for Science 或后来 artifact，归 `MULTIMODAL-REPRESENTATION`。 |
| R553 [Cherry v3](https://arxiv.org/pdf/2308.12032v3) → [v4 §4.3/Table 2](https://arxiv.org/pdf/2308.12032v4#page=8) | 拟入重要修订。两份 PDF 哈希与前述原件相同；母版已有 IFD，差额是新增预训练 LLaMA2 7B/13B 直接打分的可行性及 7B 分项退步，不能授普遍省成本。保原母事件日期，若未找到有效审阅，只做一次家族补审；当窗不因版本再评分。 |

代表排除送校准：N22 [多模态 LLM 综述](https://arxiv.org/abs/2402.12451v1) 和 C454 [音频 LM 综述](https://arxiv.org/abs/2402.13236v1) 的原榜完整题摘分别是已有方法、数据/评估与 codec 分类整理，未见可改变上述采用判断的原创对照；不把范围外的应用升为证据。[OpenAI 当窗状态首报](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1)与次日技术归因分开，前者只是状态，不送机制候选；Meta 目录标签与 CoT 旧版缺口按前文隔离。第二批 12 项及其余具名 Replace 另送，不冒用这份校准。

## 五个具名修订定点复算

对上述共享榜逐条核 Replace 的原家族，并比较下列精确父、子版原 PDF 的受影响段落和表。这里的拟入、拟排仍待非作者校准；不是通篇像素比较，也不重计旧机制。

| Replace | 原件对照、实际差额与建议 |
| --- | --- |
| R530 STARS [v3](https://arxiv.org/pdf/2306.06770v3) → [v4](https://arxiv.org/pdf/2306.06770v4) | **拟排。** 父版 §§4–6 已有同一审查、修订、选择、人工确认及目标/任务学习边界；两版 Tables 2–3 保持既有比较，特别是 Table 3 的三任务完成率和方差逐项未变，10 次重复仍仅是无人工分支，主表仍单次。新版改写解释和示意、增演示入口，不是独立新验证、具身可靠性或相同预算下更优。只看普通模拟/任务聚合。 |
| R637 DRAG [v1 §§5.3–5.6](https://arxiv.org/pdf/2312.08976v1) → [v2 §§4.2、4.5 Tables 1、4](https://arxiv.org/pdf/2312.08976v2#page=7) | **拟入重要修订，仅普通仓内软件补全的有限聚合。** 旧 Table 1 合并任务、Table 2 针对另一任务上的检索形状/串行训练；v2 重新展开相同 350M 生成器和 RepoCoder 输入筛选，Prompt / DRAG 的 chrF 25.2/40.0、实体 recall 0.27/0.48。新 Table 4 联合训练 embedder 与 generator 对仅训练 generator，chrF/recall/precision 为 38.5/0.35/0.27 对 39.0/0.34/0.30，边际不一致，不能把主要收益全归联合训练。字符匹配不是代码正确、权限或净速度；不引 shell/执行实例或攻击复现。 |
| R668 SelectLLM [v1](https://arxiv.org/pdf/2401.16553v1) → [v2 App. D/Tables 10–11](https://arxiv.org/pdf/2401.16553v2#page=14) | **拟入重要修订，限 Dolly。** v1 已有同样本预算和跨集选择，v2 新增相对全量的代价参照。Table 10 中 Dolly-15k 与 3k SELECTLLM 的 ROUGE-L / cosine 为 0.292/0.689、0.289/0.686，不是同总成本，也未胜全量。危险歧义：Table 11 的标题为 Cleaned Alpaca，但正文表仍印着 Dolly-15k 和完全相同的两行；不能把它认成第二个独立数据集结果，无原作者更正或对应确切资产不采用该表。 |
| R676 UNIHD [v2](https://arxiv.org/pdf/2402.03190v2) → [v3](https://arxiv.org/pdf/2402.03190v3) | **拟排本次增量。** §5/T2 的文本规范化后对齐，claim/segment、I2T/T2I 和两评委分轴均为原比较；属性级反侧、错误或无用工具证据和正确证据未被采纳的局限原版已有。图题/阐释改动不当新评测或新机制；仅保防御聚合排除，无需复读提示、操作或样例。 |
| R713 Humans or LLMs as the Judge [v1 App. A](https://arxiv.org/pdf/2402.10669v1) → [v2 App. A.1/§3 位置偏差](https://arxiv.org/pdf/2402.10669v2) | **拟入重要评估人口纠错，纯防御聚合。** v1 写 60 名入选者并另报 2162/2367 评价任务，v2 改 79 名入选者且该附录处不再列任务总数；所核 Table 2/位置偏差段对齐。不能从头数修订断言重标或提高统计权重，也不能移旧任务数给新样本；应要求冻结参与者、题对和有效标注分母才能跨版本比较。只收人数、分母和表的可比性，不采个体信息、操纵内容或复现。 |

R637/R668/R713 若经独立准入，须对准新证据做必要深入；没有可复用的有效母审阅时只评家族一次，不迁首发。

## 第二批准入送审

复用上述同一 BJT 日窗与 06:28:20Z 原榜；12 条均逐号匹配 New 的 ID、题摘身份及 `/private/tmp/asd-nash0222/` 目录内实际 HTTP 200 的 v1 HTML（131,033–462,414 bytes）。以下补齐决定正式审到何处的原件位置和可复用问题，不是证据完成。上一节的 R637/R668/R713 与两个拟排本次差额可并行校准，不和这 12 个首发混数。

| New 与原件 | 拟准入边界 |
| --- | --- |
| N16 [EBFT v1 §§3–4/Tables 1、4–6](https://arxiv.org/html/2402.12419v1#S4.T4) | 对同稀疏形状上逐块恢复的质量/成本控制，不把前窗已有实现当今天新代码；Table 4 是 20% 稀疏度的训练成本，不是 Table 5 的结构或服务墙钟。区分 mask 同时变与冻结支持。 |
| N19 [Tables as Images? v1 §4/RQ1、3](https://arxiv.org/html/2402.12424v1#S4) | 同任务比较表示交付，严禁把所有换渲染、换提示、换模型的数作单因素；Table 5 固定视觉格式分列，原图、列色、行色不一定同向，Fig. 6 是一例不是总体。仅 v1；后发版不代表本日证据。 |
| N28 [Artifacts or Abduction v1 §§3–6/Table 2](https://arxiv.org/html/2402.12483v1#S6.T2) | 仅防御评估：选择题去题干后仍有读数，要和记忆、候选分布、恢复题意分开；可用匹配与答对分层，不收操纵、猜测窍门或执行设置，不从选项正确批准推理。 |
| N70 [Confidence Matters v1 §§2–5/Figs. 2–3](https://arxiv.org/html/2402.12563v1#S5) | 分辨不该改与改得对，检查在同任务的错转对、对转错以及真正触发人群。阈值和额外模型调用另算，置信不是正确性认证。 |
| N134 [Tree-Planted Transformers v1 §§3–5/T3](https://arxiv.org/html/2402.12691v1#S4.T3) | 有限小树库监督部分层/头再继续普通训练，和始终执行显式语法结构不是同法。SyntaxGym 与 BLLIP 的工作点受任务、监督量及训练配置约束，不直接给普遍模型扩展规律。 |
| N165 [Model Composition v1 §§3–5/Table 4](https://arxiv.org/html/2402.12750v1#S5.T4) | 已有模态模块到同一骨干的组合，分开位置分化和组合时的参数干扰；依赖模态资产可比和接口兼容。仓创建日非首发；不把零样本分当场景泛化或忽略基础各支训练。 |
| N214 [MoELoRA v1 §§3–4/Tables 3–6](https://arxiv.org/html/2402.12851v1#S4.T3) | 对比式专家分化和选中多少专家分别消融，非首次 LoRA+专家。辨别不同作者的同名旧稿；参数规模、激活和实际派发费用不同，不能从降loss或路由图证明分工不可替代。 |
| N258 [GumbelSoft v1 §4/Fig. 4/Tables 2–3](https://arxiv.org/html/2402.12948v1#S4) | 仅合法部署的防御性检测聚合：多样性、文本质量、检出与误报分读，AUROC 图不直接等于固定误报下的生产性能。不纳算法配方、移除/规避操作、身份样例或可运行配置。 |
| N297 [Learning to Check v1 §§3–4/Tables 1、3–4](https://arxiv.org/html/2402.13035v1#S4.T3) | 自查和修订通过不同训练监督获得，审特殊格式、正确与错误推理的人口、错转对与对转错。只取普通算题，教师/样本采集及多轮额外费用不免费。 |
| N310 [GLAN v1 §§2–3/Tables 1、3–4](https://arxiv.org/html/2402.13064v1#S3.T3) | 课程目标控制覆盖，不等数据完全不借既有分类；T3 的 loss 检查不是训练来源无污染证明。只核普通任务的功效反侧、教师及分类成本，不纳专域路线或未验证的通用零数据承诺。 |
| N378 [Bayesian Reward Models v1 §§4–5/Fig. 1、App. C](https://arxiv.org/html/2402.13210v1#S5.F1) | 在相同 best-of-n 预算下看 reward 不确定性是否约束挑选极端分；绑代理 judge、冻结生成器、候选和域外性。仅小模型离线选样，非确证概率校准、RL policy 或安全约束。 |
| N381 [Softmax Probabilities v1 §§4–5/Tables 1、4、Fig. 5](https://arxiv.org/html/2402.13213v1#S5.T4) | 以多选单次输出的分数测正确率排序与拒答覆盖，两种阈值工作点分看；保弱基线时不可靠，不能把多选的分数当所有自由生成的正确概率。 |

排除回点：OpenReview N227 的 05-03 存档 PDF 本轮复算与 ICLR 正式 PDF 同 SHA；仍非 2023-10 版，不能拿后稿解除早期开卷的版本差不确定。Meta 水印家族在可读 [02-26 02:34:57Z 原榜](https://web.archive.org/web/20240226023457id_/https://arxiv.org/list/cs/new#item60) New #60，核的是实际 arXiv 公告在窗外，并不证明 02-21 Meta 网页无独立作者正文；仍只按前述条件重开。

## llama.cpp 当窗实际触发

因作者模型发布和明确执行/正确性变更，定点重放 [llama.cpp 官方主线日期页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-20&until=2024-02-23)的内嵌 `commitsRefRoute.commitGroups`，实际页面 SHA-256 `5aa2434392e0a33db44a4a5739fe5fc6668f7bac59e8dc54c9ea279f5b947e07`。页面共 35 个唯一提交，以 `committedDate` 转 UTC，窗口内 13 条（02-20 17:30:27Z 至 02-21 15:33:54Z），最近窗外左/右哨兵分别 #5593 02-20 14:58:27Z、#5646 02-21 21:18:23Z。下列是该实现的主线合入事件，非 PR 开启时刻或发布包、模型首发及运行实测。

| 主线原件 | 作者准入建议与补丁边界 |
| --- | --- |
| [#5553 LLaVA 1.6 服务图像交付](https://github.com/ggml-org/llama.cpp/commit/6560bed3f066c876682464762cad90f1e28e3f1b)，02-20 19:07:22Z；[配套 #5632 转换](https://github.com/ggml-org/llama.cpp/commit/cc6cac08e38e32bf40bbe07e9e8f8f0130b5fd94)，02-21 13:36:57Z | 从服务端假定预处理只返一张单一 patch 网格，改用共用 LLaVA 嵌入器，同时返回图像 embedding 和实际 token 数。配套改动不再覆盖输入权重文件、示例转为跳过未知张量，仍产 projector；看作同模型接入的运行与产物配套，不是第二个论文家族，不签任意图像尺寸运行或无损。 |
| [#5590 IQ4_NL](https://github.com/ggml-org/llama.cpp/commit/a14679cc30c785e75d38028bae6ec39c6209ddef)，02-21 09:39:52Z | 新 32 元素块非线性 4-bit 权重表示有独立 GGML type/量化入口、CPU 和 Metal 路径，以及所示 CUDA 转换/量化 matvec dispatch 与支持判定；测试注册不等测试通过，不授整套后端、任意形状或真实性能。 |
| [#5631 Gemma 支持](https://github.com/ggml-org/llama.cpp/commit/580111d42b3b6ad0a390bfb267d6e3077506eb31)，02-21 13:08:22Z | GGUF 架构/张量名、RMS epsilon、Q 与 KV 张量维度和实际计算图一起绑定。补丁没有 HF 转换、完整后端能力或运行结果；对 Gemma 首发候选作为另一个同家族实现事件记证据，不另算一个 Gemma 家族。#5646 输出卸载和更新的转换节点均不在本窗。 |
| [#5634 健康探针与槽状态读取纠错](https://github.com/ggml-org/llama.cpp/commit/1ecea255ebb70750b52688393f37a63606b90e3f)，02-21 14:47:48Z | 读取移入持有槽位状态的任务循环，由请求线程等待返回快照，消除这一处直接跨线程读取；仍保前次默认/可选的状态码分责。快照不等队列准入授权或未来容量，还要消耗任务队列等待。只取防御的一致性约束，不提槽位数据内容、竞争复现或 SLO。 |
| [#5622 上下文移动的 BOS 纠错](https://github.com/ggml-org/llama.cpp/commit/89febfed9322c8849520dc63c93ee4f5fd72556e)，02-21 15:33:54Z | CLI/server 不再假设每个模型多一个 BOS；有效保留数同时定义删 KV、移位置和 server token 镜像移位。不泛化为动态窗口性能或支持任意 tokenizer，保版本实际自动添加标志，未运行回归。 |
| [#5633 GGML 卷积 batch 轴纠错](https://github.com/ggml-org/llama.cpp/commit/eccd7a26ddbff19e4b8805648f5f14c501957859)，02-21 14:17:10Z | 同步包只送有证据的窄项：im2col/matmul 后先按实际 batch/输出通道形状恢复，再 permute/contiguous 交付 ABI，而非直接 reshape 成目标逻辑形状。检查 N>1 及复制开销，未跑实例；其余 src 读取改从目标节点的引用取，是同步接口重构，不另算新 kernel。 |

剩余 6 条普通处置：#5611 文档，#5616 CUDA debug 构建，#5624 SYCL 名称，两个 README 更新（hot topics、#5629），仅同步游标的 GGML sync（`5022cf24`）。13 条数量含 #5632 同家族配套，不把日常维护拆成候选。六组的来源范围和补丁准入已由非作者在对话中复算；作者据最终补丁写入[日报 §3–4](../../22/README.md#4-证据与知识整合)。#5631 归原 Gemma，#5553/#5632 合作一组。未编译、运行或验收部署；这里不代替对正式证据的独立复核，也不签日级。

## 主题补漏：后续 New 准入

从冻结 1–748 记录按形成能力、训练/适配、推理/硬件、视觉/生成、评估和 Agent 分层补检题名，逐项读取下表具名题摘与确版相关节题和表的实际入口。下列全部是同榜 New、v1 正文实际可取；有真正去重反信号再定点，不以提交日当发行。只送会改变具体选择的命题，不定义全榜待办或已收口。

| New 与确版入口 | 独核准入关键 |
| --- | --- |
| N8 [TA-DFKD v1](https://arxiv.org/html/2402.12406v1#Sx4.T3) | 教师只筛可用样本，不把其类先验硬塞给生成器；比较同 CIFAR、不同 ResNet 教师的崩溃与多样性，限视觉分类的蒸馏反证，不写成语言模型的已验证结果。 |
| N30 [DUST v1](https://arxiv.org/html/2402.12486v1#S5) | 模型能识别语言欠定与能解释、不替用户猜全是不同资格。核 §§5–6 的题型和归一化，非通用人意识别。 |
| N52 [Parallel Structures v1](https://arxiv.org/html/2402.12530v1#S5.T2) | 按相互学习信号消融预训练并行结构、再验 ICL；与等量随机删除和排除简单 n-gram 后的反侧分读，不把单模型续预训当架构定律。 |
| N61 [TrustScore v1](https://arxiv.org/html/2402.12545v1#S3.T1) | 模型回答互相一致只是内部行为代理，外部事实支持应另验；检相关系数与条件性，不让无参照分成为真实性。 |
| N62 [Multilinear MoE v1](https://arxiv.org/html/2402.12550v1#S4.T3) | 用因式张量隐式计算多专家而非离散路由，比较同参数视觉训练和实际载荷；只取一般视觉聚合，不推广到 LLM decode 或身份样本。 |
| N89 [Reflect-RL v1](https://arxiv.org/html/2402.12621v1#S6) | 冻结反思器参与在线训练后的策略表现；区分 warm-up、反思与在线访问成本及无反思对照。只保良性模拟聚合，不授自主动作权限。 |
| N106 [RUTEd Evaluation v1](https://arxiv.org/html/2402.12649v1#S4) | 比较简短代理测试与较长生成的分模型排序是否一致；结果以研究的样本和标注为限，不纳群体定性判断或真实部署推断。 |
| N111 [HyperMoE v1](https://arxiv.org/html/2402.12656v1#S4.T3) | 稀疏选择并未阻止用未选专家信息生成补充模块；须比参数、激活、训练样本吞吐和下游，不能把少路由等成无额外计算。 |
| N115 [SoftQE v1](https://arxiv.org/html/2402.12663v1#S3.T2) | 蒸馏扩写后的查询表示，线上不再每次生成扩写；BEIR 域外和 MS MARCO 域内结果差异决定是否采用，训练及建索引费用另算。 |
| N142 [MVDiffusion++ v1](https://arxiv.org/html/2402.12712v1#S4.SS3) | 多视角共享读取与训练时少合成一些视图是两种选择；在普通物体比较可见/未见视图质量和显存，模型未输入显式位姿不等几何正确。 |
| N151 [Diffusion Posterior Sampling v1](https://arxiv.org/html/2402.12727v1#S3) | 最坏例即使无条件采样易，观测约束下也可能难；只核假设、复杂度量和结论，非所有实际图像恢复都慢，不纳专域应用或技术构造复现。 |
| N160 [MuLan v1](https://arxiv.org/html/2402.12741v1#S4.T3) | 逐物体处理有跨步反馈与重试费用，核保留已生成区域、分项组合与独立人工/模型效标。仅普通物体，不取身份、仿冒或高影响用途。 |
| N192 [SymBa v1](https://arxiv.org/html/2402.12806v1#S5.T2) | 符号搜索器保控制，模型只提局部证明候选；看题能否答与证明是否有效各自分母，只限普通逻辑和数学，不取专域。 |
| N199 [Labelled Sample Break-even v1 §4/Fig. 2、App. C](https://arxiv.org/html/2402.12819v1#S4.F2) | 比较小专模与未调大模型达到同档质量所需样本，保留方差、任务与预算差；按不同基线查 App. C，不把任一样本阈值外推。 |
| N200 [ASCEND v1](https://arxiv.org/html/2402.12820v1#S6) | 非线性算子近似与小 ViT 低精度训练协同。面积延时积、局部误差和整模型分类三份证据须分开，不拿小硬件设置写生产加速。 |
| N208 [PromptKD v1](https://arxiv.org/html/2402.12842v1#S4.T2) | 调教师提示分布以适配学生，而非单纯换大教师或删 loss；学生质量与老师/学生双前向费用必须同时看。 |
| N213 [Pre-Instruction-Tuning v1](https://arxiv.org/html/2402.12847v1#S4.T1) | 调换学习如何提问与继续预训练新文本的次序，以读出检验吸收，不把文档 PPL 当新事实可答；保训练/数据和跨域反侧。 |
| N222 [Backward Lens v1](https://arxiv.org/html/2402.12865v1#S3.SS3) | 用反传要素而非只读最终梯度/权重做词表投影；代数分解可证并不证明投影解释是知识存放因果，不采可操作模型操纵。 |
| N240 [RealCompo v1](https://arxiv.org/html/2402.12908v1#S5.SS2) | 比较同采样下不同布局模型/文本模型交接的真实性与组合性，双去噪/引导有成本。只普通物体聚合，与 N160 的跨物体循环不合并。 |
| N242 [ReHAC v1](https://arxiv.org/html/2402.12914v1#S3.T1) | 人工介入时机被单列为决策，不只比较有人/无人；核离线模拟的代理人及真实介入预算，限普通任务，不采异步自动执行或现实授权推断。 |
| N271 [Visual Style Prompting v1](https://arxiv.org/html/2402.12974v1#S3.SS1) | 稳住内容与吸收参考风格的碰撞可分开评，同 denoiser 的单支对照与内容泄漏；只取无人物普通场景的聚合，不采仿冒。 |
| N287 [Code Needs Comments v1](https://arxiv.org/html/2402.13013v1#S4.T5) | 针对自然语言和程序对齐的训练语料干预，分评论密度、过滤、生成评论和训练 token；只评普通编码，不纳漏洞任务或执行样例。 |
| N302 [Conversation Retrieval v1](https://arxiv.org/html/2402.13043v1#S4.T3) | 训练时摘要生成与部署时学生检索表示拆开，固定 reader/N 对照摘要对话选择和状态正确率；非原会话的逐事实恢复。 |
| N304 [StableKE v1](https://arxiv.org/html/2402.13048v1#S5.SS3) | 用释义和周围事实训练代替局部写权重定位的前提，核连续编辑、范围外与一般能力，限普通对照，不取攻击/高影响应用。 |
| N320 [Slot-VLM v1](https://arxiv.org/html/2402.13088v1#S4.T2) | 两种采样率/空间分辨率的 slot 消费不同信息，保真实视觉预算及单支反侧，不能把少输入 token 写成全链必省。 |
| N326 [ELAD v1](https://arxiv.org/html/2402.13098v1#S6.T2) | 解释不确定性影响选标哪题，教师修订影响标什么；核同注释预算与庞大推理采样成本，限普通推理而非逐步解释真值。 |
| N332 [Restart-Incremental Transformers v1](https://arxiv.org/html/2402.13113v1#S5.T2) | 后到 token 下重算状态与输出修订分开，按歧义切片和重启访问条件比较；不推所有生成模型都须重算或修订就是正确。 |
| N339 [TreeEval v1](https://arxiv.org/html/2402.13125v1#S4.T2) | 自适应问题与固定评估所覆盖的能力不同；只看有限模型人群、问题成本和重跑稳定性，动态出题并不自动防污染或保证可比性。 |
| N345 [Hidden Space of Language Adapters v1](https://arxiv.org/html/2402.13137v1#S3) | 多层分布作用与最后层读出目标语言分开；少数 adapter 层跳过的反侧是有限读数，不普推无损剪枝或一个隔离语言空间。 |
| N348 [Neural Network Diffusion v1](https://arxiv.org/html/2402.13144v1#S3.T2) | 从已训参数子集学分布，核固定部分、原训练轨迹/附加训练费以及样本差异；不是从任意架构无训练生成权重。 |
| N350 [OLViT v1](https://arxiv.org/html/2402.13146v1#S5.T3) | 物体状态与语言共指分别累积并交付解码器，盖两个数据集和去支路的边界；不把跟踪准确与对话最终成功合成。 |
| N398 [TofuEval v1](https://arxiv.org/html/2402.13249v1#S5.T3) | 句级独立人标和摘要整体判定不等；聊天总结场景的专业指标反超模型评委，检粒度、错误结构及相互一致性，不取隐私实例。 |
| N403 [CounterCurate v1](https://arxiv.org/html/2402.13254v1#S4.T4) | 锁数量/方位或语义改动检组合作用，区分合成训练与人标原始测集及 CLIP/LLaVA 差异；只保普通物体、反侧和评价人口。 |

普通代表排除留给分层抽核：N13 的可微博弈/固定 MARL 环境没有文本模型或跨系统协作接口对照，不将其收成 LLM 多 Agent 控制法；N157 只验证专用 ResNet 检测系统的迁移调参，未见基础模型 PEFT 预算或部署机制变化；N273 是具体图节点分类适配，尚缺区别于同任务图模型的通用系统增量；N331 的公开/隐藏题库划分可作来源线索，不由排行榜或私有一半证明未污染；N113/159/164/363/387/402 是医疗、金融等专域，不延伸实施。N162/176/181/264/384 等敏感路线不追攻击、逆向提取或复现，排除不等于系统安全。此前 N22/C454 两类综述的正式抽核范围不变。

## Replace 后续边界与撤回

限定长上下文、训练和系统机制的高信号修订；在冻结榜对位家族，用 arXiv 版本史与相邻公告分开同一家族的换版，再以父/子版 HTML 的正文、表与题注做定点比较，不把可抽取相同扩大到图像和整个附件。

- **R639 正式排除。** [2312.10993v2](https://arxiv.org/abs/2312.10993v2) 提交 02-20 05:57:51Z，精确版本标为 withdrawn，作者注明部分结论不正确；不评分、不用于 Books，也不借八月后续版填补本窗。只记录撤回及证据不再可用。
- **R584 GeM-CoT 拟入重要修订。** [v2](https://arxiv.org/html/2310.06692v2) 已有混合任务的分类选样；[v3 §3、§5/Fig. 4、§6/T6](https://arxiv.org/html/2310.06692v3#S5.F4) 新增随流批的演示缓存更新和按阈值的类型匹配，使用五批各 400 的 BBH 对照。T6 仍见自动匹配和有正确类型的离线参照互有胜负；不写成一般成本为零，也不把不同版本数据集表当同人口复测。限普通推理。
- **R585 DTR 拟入重要修订。** [v1](https://arxiv.org/html/2310.07138v1) 的计算开销表在 [v2 §5/T3 与附录](https://arxiv.org/html/2310.07138v2#S5.T3) 中迁到 App. E（T7），不是新增。实质差额为 T3 训练步数对照：DiT-XL/2 7M 步 FID 2.27、2.35M 步 2.55，DiT-L/2 + DTR 2M 步为 2.33，同时改模型和步数，非等预算因果；T8 的额外掩码分支是另一个对照。只取普通 ImageNet 聚合；v3 02-21 04:00:06Z 提交并确见[下一榜 Replace #540](https://web.archive.org/web/20240222022656id_/https://arxiv.org/list/cs/new#item540)，不充本次 v2。
- **R593 Context Utilization 拟入重要修订。** [v2](https://arxiv.org/html/2310.10570v2) 已有位置与 MiddleSum 对照；[v3 §4.1/Fig. 4、Fig. 5、App. B](https://arxiv.org/html/2310.10570v3#S4.F4) 新增 Multi-News 上 GPT-3.5 细分评估：同一唯一相关文档移动位置时，流畅/整体质量变化较小，信息量/归属呈 U 型。新增 KS 与不同人口汇总不能作为同一指标；相关文档被显式标出，非开放检索。只保可复用的「写得好与确实利用中间证据分开」。
- **R628 Fakepedia 拟入重要修订，纯防御诊断。** [v1](https://arxiv.org/html/2312.02073v1) → [v2 App. C/T2](https://arxiv.org/html/2312.02073v2#A3.T2)。主 Table 1 所核数值不变，检测器的 92.8%/76.3% 从旧 §7 移到新 App. E，不是新增。差额仅 App. C/T2 增列受控分析人口的分模型 grounded accuracy：GPT-2 1.5B 与 Llama2 7B，FP 36.8%/58.9%、FP-MH 4.9%/5.5%；不能冒充主表总体或同数据机制增益。所测合成冲突不认证事实真假、传播风险或修复，不采用构造、干预设置、欺骗操作或复现。
- **R646 BOSS 拟入重要修订。** [v2](https://arxiv.org/html/2312.16414v2) → [v3 App. E/T8](https://arxiv.org/html/2312.16414v3#A5.T8)。主要 FID 表数值不变，新增对原速度场的低秩轨迹训练比较；rank 4 可训练量是全秩的 2.02%，不是推理时长或全部训练显存，原速度场与采样费用仍在。仅聚合参数与质量取舍，不取人物样本、身份生成或应用配方。
- **R655 MAPLE 拟入重要修订。** [v1](https://arxiv.org/html/2401.07598v1) 原有秩/精度等比较；[v2 §3/Figs. 2–4、§4/T2](https://arxiv.org/html/2401.07598v2#S3.F2) 扩展不同多语训练集及语言多样性的控制，区分训练语种覆盖、下游 Belebele 切片及 rank/量化受测范围。Table 2 的最佳配置是选后人口，不能平均当独立泛化，也不证明改一项的因果。
- **R681 FedMeZO 拟入重要基线纠错。** [v1 §5.2/T1/Fig. 1](https://arxiv.org/html/2402.05926v1#S5.T1) 在正文与表注明 BP-based SGD，[v2 同节](https://arxiv.org/html/2402.05926v2#S5.T1) 一致改称 BP-based FedAvg，明确是联邦聚合比较、非一般单机 SGD。三组 GPU MiB 数字逐项不变，例如 Dolly-Meta 26,571/10,061；正文仍用约 300 轮举例，不能当新增测量、同时间加速或两个独立基线。不反推两版底层运行配置/代码相同；局部有效秩假设仍在，核同学习率、异质切分、客户端和轮数与时间的定义。
- **关键对照保持的具名排除。** R550 [PMET v4](https://arxiv.org/html/2308.08742v4)/[v5](https://arxiv.org/html/2308.08742v5) 的编辑、释义和局部性三表文本相同；R571 [v2](https://arxiv.org/html/2309.17415v2)/[v3](https://arxiv.org/html/2309.17415v3) 的 Table 2 所核评分不变，新增首图和改写附录不保作新防御试验；R573 [MiCRO v2](https://arxiv.org/html/2310.00967v2)/[v3](https://arxiv.org/html/2310.00967v3) 的正文、表与题注对位无变；R599 [Variator v1](https://arxiv.org/html/2310.15724v1)/[v2](https://arxiv.org/html/2310.15724v2) 八表/五图一致，正文一处修改非新增实测；R604 [v3](https://arxiv.org/html/2310.19531v3)/[v4](https://arxiv.org/html/2310.19531v4) 改 InfoEntropy Loss 名为 MiLe，所核分项数值同，v5 另见[下一榜 #554](https://web.archive.org/web/20240222022656id_/https://arxiv.org/list/cs/new#item554)；R641 [v2](https://arxiv.org/html/2312.11456v2)/[v3](https://arxiv.org/html/2312.11456v3) 的十表、六图题相同，只补正文过渡；R657 [PRewrite v2](https://arxiv.org/html/2401.08189v2)/[v3](https://arxiv.org/html/2401.08189v3)、R678 [LESS v1](https://arxiv.org/html/2402.04333v1)/[v2](https://arxiv.org/html/2402.04333v2)、R716 [v1](https://arxiv.org/html/2402.10949v1)/[v2](https://arxiv.org/html/2402.10949v2) 的显示正文、表和题注对位无变；R705 [v2](https://arxiv.org/html/2402.10184v2)/[v3](https://arxiv.org/html/2402.10184v3) 的主要定理讨论与表相同，R733 [v1](https://arxiv.org/html/2402.11821v1)/[v2](https://arxiv.org/html/2402.11821v2) 所核 7 表 7 图题相同，摘要措辞不作新结果。只独核差额，不重开既有有效母事件。

## Cross 原分类与归窗补检

定点读相邻的普通语音前端/codec 与训练优化理论；CS Cross 本身不证明原分类当日首公开。下列四个 v1 均于 02-20 19:00Z 截点前且晚于前一入批截点提交。按同期 arXiv 日历/发号规则，最早可能 02-21 01:00Z；其同 ID DataCite 均由 `arxiv.content` 登记且 `findable`，最晚界也在 02-21 BJT。它们在前一 CS 冻结榜无相同 ID；不使用前榜缺失作为原类别首公开证据。

| Cross、原类及注册 | 作者侧范围 |
| --- | --- |
| C432 [Plugin-SE v1 §§3–4](https://arxiv.org/html/2402.12746v1#S4.T2)，eess.AS；[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.12746) 03:11:27Z | 拟入，只评普通下游 ASR/增强聚合；统一静态去噪器未必交付下游期望的信号，按目标任务/增强分开核干净与有噪条件；不纳身份识别或个体声音。 |
| C433 [Learning under Singularity v1](https://arxiv.org/html/2402.12762v1#S4)，stat.ML；[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.12762) 03:11:49Z | 定点排除：用 WAIC 经验损失与类 sBIC penalty 改小模型选择，有低秩回归和高斯混合的实例；需相应学习系数，目前无模型训练/配置选型可复用对照，不据此重写规模定律。 |
| C434 [SGD with Clipping v1 §§3–6](https://arxiv.org/html/2402.12828v1#S5)，stat.ML；[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.12828) 03:13:24Z | 拟入深入。按样本取稳健位置统计和跨步迭代估计是两条分析；若干 clipping 形式的解释依赖目标与噪声假设，不是所有 clipped mean 等于样本中位数，也不证大模型无爆发、正式隐私或对任意恶意节点安全。只取普通优化理论与合成对照。 |
| C442 [Codec-SUPERB v1 §§3–4](https://arxiv.org/html/2402.13071v1#S3.SS2)，eess.AS；[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.13071) 03:19:09Z | 拟入，仅普通 codec 接口：信号重建分与真实下游 readout、bitrate、压缩预算应分开，不能让单一 leaderboard 判 tokenizer；不纳个体语音与身份选择应用。 |

普通近邻排除：C444 的界限定复合高斯展开网络的特定信号估计，不作基础模型训练证据；C448 的空间邻队单站泊松模型未含模型驻留、服务时间与资源状态，不把排队词近似当推理 scheduler；C450/451 的特定说话者分离用途不引入本日普通非身份接口，且周末提交对应的名义最早界与 02-21 登记跨 BJT 日，前一 CS 榜缺 ID 不足以确定原类别首公开，不纳入候选。C454 仍按综述样本复核。

## Cross 与后段修订作者证据

- 非作者在对话复读 C432/C433/C434/C442/C444/C448/C450/C451 原榜完整题摘和四个原类注册对象；准入 C432/C434/C442。C433 只因缺可转移系统或选型对照排除；C444/C448/C450/C451 的范围排除不承诺日期已由前榜缺失确认。三个已准入的固定 v1 证据已进[日报 §4](../../22/README.md#4-证据与知识整合)。
- R584/R585/R593/R628/R646/R655/R681 经非作者复核确版段表后准入当窗差额，已进日报；R628 限防御性聚合，R646 限参数账，R681 的基线标签更正不转为新增测量。R639 以作者撤回的精确版排除、不评分。此记录不扩及其余具名修订的独立排除或 33 条 New 的独立准入。

## 首两批作者证据

- [第 1 批独立准入](INDEPENDENT_FIRST.md)的 7 项、[第 2 批独立准入](INDEPENDENT_ADMISSION_SECOND.md)的 12 个 New 与 R637/R668/R713 已投影到[日报 §3–4](../../22/README.md#4-证据与知识整合)。依据仍为本日冻结榜和上述精确版本；这里是作者证据落盘，不是非作者证据或日级签收。书稿未改。
- R530/R676 按第二批回执只排本窗定点核对的版本增量，不能从旧结果一致推出全文、全部证据与产物等同。R668 限 Dolly Table 10；Table 11 标题与重复表身不符，需作者更正或可核的确版运行记录方可重开。R713 的旧两组任务数不随 60→79 的入选人数修订迁移。
- 下一批准入可直接复用本机 `/private/tmp/asd-nash0222/`：上列 33 个 New、3 个拟入 Cross 的 v1 正文及 7 个拟入修订的精确父子版均已核本地正文和引用锚点；Cross 原类另有同目录 DataCite JSON。工程 6 组底件是同目录 7 份 `llama-<PR>.patch` 和 `llama-mainline.html`，首行 commit ID 及页面 SHA 可与上表复算；处置见[工程小节](#llamacpp-当窗实际触发)。
- 33 个 New 的原榜序号、精确 v1 正文标题和引用锚点已再次对位，日频清单 14 个来源均有正文行，另列两处实际触发；这是入口和记录完整性检查，不解除 §2 中的机构档限制，也不算 New 独立准入。

## 第三批分组作者证据

非作者在对话中逐项读完 33 个 New 的完整原榜题摘并核 N13/N157/N273/N331 代表排除。作者仅据 [冻结原榜](#同期原榜)对应的确版 v1 投影三组，不用后版；此处不代替 §4 的非作者证据回查。

- [A 组：N8–N151](../../22/README.md#ta-dfkd-v1)，11 项。N106 限评估协议与模型排序迁移的聚合；N151 限定理的假设和存在性，不采构造。
- [B 组：N160–N287](../../22/README.md#mulan-v1)，11 项。N242 只普通离线问答的模拟人及介入算账；N271 只无身份普通对象；N287 只普通代码生成聚合。
- [C 组：N302–N403](../../22/README.md#conversation-retrieval-v1)，11 项。N304 只回归分母与聚合，不采用操控；N339 与固定评测相关不等抗污染；N348 需要原先训练的权重；N403 只无身份普通对象的关系评价。

## 来源收口与独核交接

- [同期原榜](#同期原榜)按实际 02-21 榜的三类 404/51/293 核到段尾；原榜提取、主题筛查和具名版本定位已处理，未将长榜逐篇全文化。Cross 定点准入、后段重要 Replace 及 33 New 的题摘准入已由非作者确认。覆盖仍须独核归窗、实际停止边界及尚未抽核的具名、普通排除，不等于没有遗漏。[llama.cpp](#llamacpp-当窗实际触发) 35/13 已有独立复算；最终材料只证补丁。
- 日频 14 行齐备。OpenAI、Qwen 的注册入口和 arXiv 为限定范围已检查；小米 MiMo 尚未存在，腾讯混元仍按授权暂停。Anthropic、Google、Meta、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 的历史缺口继续隔离，不以可见子集报全渠道为零。详细复开材料见[机构核查](#机构原件与当窗复算)及报告 §2；Seed 只核 47 个实返对象，另外 5 个没有覆盖。
- OpenReview 的 CoT #227 是专项版本缺口，现有论坛足以否定本窗首发，不能用后来的同稿证明本窗版本没增量；仅以更早精确正文和明确新增段重开。未发现另一项必须等外部原件才能写入的已准入候选。作者侧交付不代最终 Cover/Evidence/Books 复核或签 §6。

## 作者末次定点核对

- 2026-12-04 作者复算 [06:28:20Z 原榜](https://web.archive.org/web/20240221062820id_/https://arxiv.org/list/cs/new)已保存正文，SHA-256 与上文一致。三段实际分别是 #1–404、#405–455、#456–748，均为 Wed, 21 Feb 24；再核 [Qwen 官方历史第 8 页](https://qwenlm.github.io/blog/page/8/)的 03-28/02-04 相邻项和 01-25 页尾。榜次和目录不替代候选证据或其他发布渠道的覆盖。
- Seed 公共接口以 [2024 年升序](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=false&count=20&page_token=0)、US、token 0/20/40 实返 18/17/12 条；40 为 `has_more=false`，47 个唯一 ArticleID 集合与原降序完全相同，`total` 仍为 52。改 `count=52` 的第一页仍返回相同 18 条，下一页 token 仍为 20。已复算窗口两侧首对条目仍为 01-19（28）与 02-23（21）；没有证据说明差额五条是什么，也不因接口不同排序声称覆盖完整。只有补回对象或取得同期独立原件才重开。
- **N264 安全信号，作者定点排除，待独核。** [2402.12959v1 事件页](https://arxiv.org/abs/2402.12959v1)与冻结 New #264 对上，版本史仅 v1。只审 [v1 §6.1、§6.3/Table 7](https://arxiv.org/html/2402.12959v1#S6.SS3) 的防御评价。所测输出相似度下降，是固定作者评价下的代理指标；所谓效用也是改写前后的答案相似度，不是独立任务成功或权限验证，作者也未给可用的时延预算。该结果不足以选择一项可部署防护或认定保密保证；它不改变 Ch72 已明确的判断：不把模型上下文当作秘密信道，外部访问控制仍独立。只保留防御性反证边界，不采攻击步骤、复现、案例或防护阈值，不给拟排除项评分。
