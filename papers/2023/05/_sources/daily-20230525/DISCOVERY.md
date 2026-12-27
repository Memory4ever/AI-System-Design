# 2023-05-25 日报首批准入和恢复停点

## arXiv 原榜及边界

- 报告只覆盖北京 2023-05-24，即 UTC `[2023-05-23T16:00:00Z, 2023-05-24T16:00:00Z)`。[当窗精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230524&to=20230524&filter=statuscode%3A200&output=json&fl=timestamp,digest)后实取 [01:02:26](https://web.archive.org/web/20230524010226id_/https://arxiv.org/list/cs/new)与 [15:47:09](https://web.archive.org/web/20230524154709id_/http://arxiv.org/list/cs/new) UTC 两份原榜。实际正文 `announced Wed, 24 May 23`，New 1–538、Cross 539–597、Replace 598–847，两榜有序 ID 完全一致，唯一 847，页脚 1–847/847、页上限 2000。原响应 SHA-256 分别 `747637cf308ff11e07196e50742a4e266fe3c35d4bc1b6187596d40e27547582` 与 `78d77d37e3c37ac6ba7ac560bdc6c15fadc41634f13e234ad02dc480e64960d8`。
- [DataCite 同窗注册](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-23T16%3A00%3A00Z%20TO%202023-05-24T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)共享缓存 1,036、4 页，用作主题和身份发现；有具体需要时须再做每一精确 DOI 的关系与注册核验。不要把注册与提交称为公开时刻。
- 主题查 CL/LG/AI 的架构、训练和后训练、推理、共识与状态；DC/AR/PL/OS/PF 的加速、压缩与执行；CV/RO 的生成、视觉 token、感知与具身；IR/MA 的检索、评价反馈、工具选择与分工。初选对照瞄准可改变工程判断的增量，不把 847 或 1,036 作为待审阅数。边界外题材不读涉及的使能证据。

## 请主协调独立校准的第一组

已经读取表列 arXiv 精确 v1 完整题目、摘要与原榜 New 对应关系；当前不是完整候选集，也未计摘要为标准/深入证据审阅。

| 原榜及材料 | 拟准入理由与下一证据点 | 初拟评分和 owner |
| --- | --- | --- |
| #513 [QLoRA](https://arxiv.org/abs/2305.14314v1) | 冻结低比特底座与 LoRA 的激活/反向计算分开计，NF4、二次量化和分页优化器各降不同类型的峰值；需核 65B/48GB 训练、序列长度及全参比较不是同一实验。 | 3+3+3=9；`TRAIN-LORA` Ch30，先核实际已覆盖，不以论文名自动重复写。 |
| #535 [Sophia](https://arxiv.org/abs/2305.14342v1) | 低频估计对角曲率并截断逐参数更新，改变二阶训练开销，查同模型/目标 loss、数据和硬件的 steps vs wall 比较，保 GPT-2 尺度和理论假设。 | 3+2+3=8；`TRAIN-PRETRAINING` Ch28。 |
| #494 [Query Rewriting for Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2305.14283v1) | 原 query 与外部召回的语言不一致时，冻结 reader/retriever，仅训练 query rewriter 并用 downstream reward；查改写提示、SFT warmup、RL 的配平和实际提升。 | 2+2+2=6；`AGENT-RAG` Ch76。 |
| #518 [RET-LLM](https://arxiv.org/abs/2305.14322v1) | 将通用记忆从参数叙述改为可写入的关系三元组、可查询且支持随时间的新事实；核写入/更新的一致性、只读问答对照与证据数量。 | 2+2+2=6；`AGENT-MEMORY` Ch77。 |
| #521 [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325v1) | 复数生成实例交叉读推理再改答，区别投票和相互影响；核单强模型、同采样预算基线及何时群体保留共同错误。 | 2+2+2=6；`AGENT-MULTI-AGENT` Ch82。 |
| #490 [Two Failures of Self-Consistency](https://arxiv.org/abs/2305.14279v1) | 给视角转写和已完成子步骤做反事实检查，回答得对不能代替组合一致性；核四任务、四规模及一致性独立于准确度的条件。 | 2+2+2=6；`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| #76 [How Language Model Hallucinations Can Snowball](https://arxiv.org/abs/2305.13534v1) | 同一模型在前答错误的解释里制造断言，拿出独立询问又可拒绝原断言；是证据污染的可对比反事实，不支持自然事故发生率。 | 3+2+2=7；`AGENT-REFLECTION` Ch80。 |
| #182 [Do All Languages Cost the Same?](https://arxiv.org/abs/2305.13707v1) | 同义输入的 tokenization 差距在按 token 收费时改变不同群体的同任务预算；同时质量不同不能只按价格解释，查 22 种语言实际任务与价目界。 | 2+2+2=6；`PLATFORM-COST` Ch70（tokenizer 架构不在本候选复述）。 |
| #225 [Perception Test](https://arxiv.org/abs/2305.13786v1) | 将视频任务从单帧识别扩到时间、因果、记忆与空间不同证据标签，检验同一素材的多模态评价约束；核 human 与模型分母、感知单模态对照、不同训练介入。 | 2+2+2=6；`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| #198 [ALMoST](https://arxiv.org/abs/2305.13735v1) | 用未对齐模型的体量/提示差别形成偏好代理再做奖励训练，改变真人标注依赖但不等无先验；核合成偏好验证、GPT-4 评分的相对性和实际任务反侧。 | 2+2+2=6；`TRAIN-RLHF` Ch31。 |
| #347 [Towards A Unified View of Sparse Feed-Forward Network](https://arxiv.org/abs/2305.13999v1) | 分开专家块粒度与打分方式，均值选块可改变训练质量/FLOPs 取舍；检查训练尺度、每 token active params 与真实通信量是否独立，不能将 FLOPs 当训练吞吐。 | 2+2+2=6；`MODEL-MOE` Ch21。 |
| #499 [WikiChat](https://arxiv.org/abs/2305.14292v1) | 先核提取的断言、再补查新近信息，集成对话；有 head/recent/tail 分层和混合标注而不仅是总胜率，核批次、索引版本和模型调用代价。 | 2+2+2=6；`AGENT-RAG` Ch76。 |
| #67 [Scaling Speech Technology to 1,000+ Languages](https://arxiv.org/abs/2305.13516v1) | 更早公开代码/权重不在本窗重计；论文确版的跨规模语言数对照、共享与语言 adapter 以及控制的 benchmark 是本窗可能新增的证据。须对比 FAIR 原正文及作者博客，若相同实证已有早期确版则项内改判，不重复认领。 | 先作完整性/首公开校准；若为本窗首次新正文，拟 2+2+2=6，`MULTIMODAL-REPRESENTATION` Ch23。 |
| [Google Resolving code review comments with ML](https://research.google/blog/resolving-code-review-comments-with-ml/) | 同期部署把 proposal、展示、预览、人采纳与冲突合并分开；实际线上漏斗与离线 precision/recall 不是等价量尺。读原文全核心段，50% 目标 precision、52% 离线覆盖、40–50% 预览后采纳、人控三方合并；A/B 生产率仍计划中。 | 2+2+2=6；`AGENT-WORKFLOW` Ch81，具体部署证据，不提前引后续 DIDACT 论文或把采用当正确性。 |

代表性排除/保留：#62 [Multimodal Automated Fact-Checking](https://arxiv.org/abs/2305.13507v1) 全题摘是任务词汇、数据集和方法综述，未给本项目跨模态证据的新对照，拟排；#269 [A Trip Towards Fairness](https://arxiv.org/abs/2305.13862v1)全题摘声称新方法但描述不足以区分通用去偏机制与领域训练应用，须定点查对照后裁定，不默认排除重要负结果；Anthropic Interpretability Dreams 是研究愿景，现行实体摘要只描述要解决的 superposition 与扩展目标，须看实际作者正文后按增量判断。任何有害使能题只记范围排除，不采录相关正文。

## 机构日期与下次恢复

- Google Atom [精确窗](https://blog.research.google/feeds/posts/default?published-min=2023-05-23T16%3A00%3A00Z&published-max=2023-05-24T16%3A00%3A00Z&max-results=50) 1 条，`published=2023-05-23T10:51:00.007-07:00`，即北京 05-24 01:51:00.007；官方博客日期标签 05-23 是美西口径，不搬回北京 05-23。此 Atom 不代替 Publications/DeepMind。
- [Anthropic Circuits Updates](https://www.anthropic.com/research/circuits-updates-may-2023)、[Interpretability Dreams](https://www.anthropic.com/research/interpretability-dreams)现行 JSON-LD 均 `datePublished=2023-05-24T00:00:00.000Z`、两项的 `dateModified` 为 2026 年；共同午夜可能只是迁移日期字段。Circuits 主体有字典学习、数据/参数维数压力与注意力 toy 实验，可能有局部贡献；不要把整篇月更当单一证明。Dreams 的 [历史 CDX](https://web.archive.org/cdx/search/cdx?url=transformer-circuits.pub%2F2023%2Finterpretability-dreams%2Findex.html&from=20230523&to=20230528&filter=statuscode%3A200&output=json&fl=timestamp,original)最早命中 05-24 19:30:11 UTC 越过本窗上界；最早命中不是首次公开，也不能用它单证窗外，恢复同期作者 RSS、官方发布或实体的日期字段。若愿景正文确定无技术差额，日期疑义不妨碍贡献排除。
- 实读 [Dreams 同期正文](https://web.archive.org/web/20230524193011id_/https://transformer-circuits.pub/2023/interpretability-dreams/index.html)，原 Time 文本只有 `Published May 24th, 2023`，导言明确说明所述想法已在先前论文、这篇集中重述，结论限愿景。拟排除贡献，无必要追精确归窗。[Circuits CDX](https://web.archive.org/cdx/search/cdx?url=transformer-circuits.pub%2F2023%2Fmay-update%2F*&from=20230523&to=20230529&filter=statuscode%3A200&output=json&fl=timestamp,original)首份[真实回放](https://web.archive.org/web/20230524180809id_/https://transformer-circuits.pub/2023/may-update/index.html)原文无时区日期时间字段。已读压力比/几何、head superposition 和 feature manifold 小段：特征压力与训练步数共同改变观察到的几何，作者将其标作初步结果；注意力 head 的证明限单层合成 skip-trigram，未宣称现有大模型拥有相同解释。保留待定日，接受带时区的同期一方发布原件或能将首公开夹到北京 05-24 的可验早期链接文本。没有从该晚捕获或现代午夜字段补造确定时刻。
- [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-23T00:00:00&before=2023-05-25T23:59:59&per_page=100&_fields=link,date,date_gmt,title)空数组，非 FAIR 技术出版的零集；[FAIR 原域当窗 05-24 06:05:53 UTC 真回放](https://web.archive.org/web/20230524060553id_/https://ai.facebook.com/research/)已解压读到标题 `Research - Meta AI` 和六条精选链接（包括 NLLB 与 LLaMA）；原返回 gzip SHA-256 `b49e1255d92151ddb05b79516837bbd1f32e8c9a5d8fc02073ceb4e785fb0751`。没有日级发布日期或完成分页，不能替代 FAIR 同期技术目录。MMS 明列源窗 arXiv New #67，若更早网页全文可落真实窗，则按事件去重，不改任务已有日报的候选日期。
- [OpenAI News RSS](https://openai.com/news/rss.xml)可见 1,492 个 item，按 `pubDate` 实际时区折成 UTC 后本窗零项；不等机构历史研究全集。[Google Publications](https://web.archive.org/web/20230526222836id_/https://research.google/pubs/)后邻页面恢复，内嵌的 [静态 publications JSON](https://research.google/static/data/publications-9b0a415399d386eaca03d72b30f94733865268f1e39873e00a9373685b185739.json)现址 404、05-23 至 05-29 精确 CDX 返回空；[DeepMind Research 同专题精确 CDX](https://web.archive.org/cdx/search/cdx?url=deepmind.google%2Fresearch%2F&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)也未恢复本窗实体。Atom 的一条不能覆盖这两份机构目录。
- [Seed 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)：`article_type=1|2` × `x-tt-locale=US|CN`，论文 US/CN、博客 US/CN 是 11/0/0/0，`has_more=false`。逐条折算 `ArticleMeta.PublishDate` 的毫秒 epoch，本窗零项；不以 `UpdateTime` 替代或外推到未纳入现行年档的内容。[ERNIE develop 日期页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-23&until=2023-05-25)真实 HTML 的 `commitGroups=[]`，不代表 ERNIE 全技术档案为零。
- [ChatGLM-6B 日期页](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-23&until=2023-05-25)历史视图有四条北京时间 05-24 的 commit。12:11/12:53 的 [README](https://github.com/zai-org/ChatGLM-6B/commit/82c084b1cb5f2c2973cfb2119fb154f4dbc825b6.patch)／[后续 README](https://github.com/zai-org/ChatGLM-6B/commit/904912ec3d06d9eae9f118534ac326993c58aa69.patch)是文档、反馈和使用声明，后者实际增写服务注意事项；12:59 的[许可差分](https://github.com/zai-org/ChatGLM-6B/commit/875a8b248e63b2874a76f2bf735815ab646b5cfb.patch)添加中文段落、保留已有英文正文；22:10 的[差分](https://github.com/zai-org/ChatGLM-6B/commit/3e57c0e68e54f5a1976cac15c4dd949dcc69f8c8.patch)仅在 PROJECT 收录社区链接。此处只证所见文件变化，不把声明当运行时控制，也不据此解释许可证权利或补全机构目录。
- [QLoRA 作者仓 05-24 03:18:19 UTC 真回放](https://web.archive.org/web/20230524031819id_/https://github.com/artidoro/qlora)正文已实列主张、代码及 Guanaco 模型，仅证明代码/模型链接在该时已有，不能倒推全球首发时刻；与原榜 #513 同家族。Sophia 作者仓精确 CDX 近邻仅有 [05-25 18:28:40 UTC](https://web.archive.org/web/20230525182840id_/https://github.com/Liuhong99/Sophia)索引，未把 CDX 索引当正文或当窗证据；两篇各自的 arXiv 日期仍以原榜为准。
- MMS 出版身份补核：[FAIR 作者页](https://ai.meta.com/research/publications/scaling-speech-technology-to-1000-languages/)现行标签 May 22, 2023，点击官方 CDN 下载的当前 PDF 与 [arXiv exact-v1](https://arxiv.org/pdf/2305.13516v1) 都是 1,743,631 字节、SHA-256 `f83bf79e989b901b8fbf344d5940b1820534d67fd4bb3af5695d844825fbe490`；[作者博客](https://ai.meta.com/blog/multilingual-model-speech-recognition/)现行链接也直至 arXiv。当前文件身份可确定，不等 05-22 已托管此文件。短窗旧域作者页/博客 CDX 空；[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.13516)为 `arxiv.content`、`findable`、`2023-05-24T01:04:53.000Z`，与本窗 New #67 一致，不是机构 PDF 首公开时间。更早 [fairseq #5110](https://github.com/facebookresearch/fairseq/pull/5110)是不同 artifact 事件；恢复具同期 dateline 的作者网页正文、该时点的确版 PDF 回放或等价第一方发布即可重判，不搬确版公告或已验的旧 artifact 日期。
- 05-23～05-25 UTC 日期切片，精确 URL、HTTP 200 捕获过滤、取 `timestamp,original,digest`：[Qwen 博客](https://web.archive.org/cdx/search/cdx?url=qwenlm.github.io%2F&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[阿里云 Press Room](https://web.archive.org/cdx/search/cdx?url=alibabacloud.com%2Fen%2Fpress-room%2F&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[DeepSeek](https://web.archive.org/cdx/search/cdx?url=deepseek.com%2F&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[DeepSeek-LLM 仓](https://web.archive.org/cdx/search/cdx?url=github.com%2Fdeepseek-ai%2FDeepSeek-LLM&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[Kimi Platform Blog](https://web.archive.org/cdx/search/cdx?url=platform.kimi.com%2Fblog&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[Moonshot 旧域](https://web.archive.org/cdx/search/cdx?url=platform.moonshot.cn%2Fblog&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[Moonshot GitHub](https://web.archive.org/cdx/search/cdx?url=github.com%2FMoonshotAI&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[MiniMax 英文](https://web.archive.org/cdx/search/cdx?url=minimax.io%2Fblog&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)、[中文](https://web.archive.org/cdx/search/cdx?url=minimaxi.com%2Fblog&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)及 [旧域](https://web.archive.org/cdx/search/cdx?url=minimax.chat%2F&matchType=exact&from=20230523&to=20230525&filter=statuscode%3A200&output=json)均真实 HTTP 200、空 JSON。阿里云的[明确 04-11 正式介绍](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)证明 Qwen 技术源已存在，不可标不适用；此窗尚缺当期可裁目录/发布。其余也不由日期窗索引阴性判断机构不存在或无公开。

## 确版修订进展

逐一从两份 05-24 原榜匹配下列 Replace，并用官方版本历史定位所比 PDF，不用提交时刻作公开时刻。第一次确版差额：

| 原榜 | 版本及定点依据 | 作者判定 |
| --- | --- | --- |
| #664 Self-Ask | [v1](https://arxiv.org/pdf/2210.03350v1)→[v2](https://arxiv.org/pdf/2210.03350v2)，§3.4／表 2 | 新列 Self-Ask 与 Least-to-Most 的答案成本/质量对照；MuSiQue 更省生成 token 却略低准确率，且表 1、2 不同服务部署。保留版本差额。 |
| #708 Self-Verification | [v2](https://arxiv.org/pdf/2212.09561v2)→[v3](https://arxiv.org/pdf/2212.09561v3)，v2 表 2 对 v3 表 1、Limitations | 原 CoT 行相同；后版新增 SC／PAL 前向候选配合验证的行，并明言正确答案必须已在候选集。MultiArith 的高基线无新增收益；不把附加模型调用当成本配平。 |
| #760 XTR | [v1](https://arxiv.org/pdf/2304.01982v1)→[v2](https://arxiv.org/pdf/2304.01982v2)，表 2/4、§4 | v1 主表已有 BEIR 和开放问答；v2 新增 LoTTE 与 MIRACL，按训练语言数据和规模隔离判断，不把打分 FLOPs 移植到总服务延迟。 |
| #777 DSI | [v1](https://arxiv.org/pdf/2305.02073v1)→[v2](https://arxiv.org/pdf/2305.02073v2)，§2、Limitations | v1 已有 TREC DL19/20 表 2；v2 补明确实验按无重复文档的假设、相关序教师与评价 reranker 的相似可能。限制结论而非补造新实验。 |
| #721 REPLUG | [v2](https://arxiv.org/pdf/2301.12652v2)→[v3](https://arxiv.org/pdf/2301.12652v3)，检索加权、LM 似然教师 KL 和主表 | 公式排印/用语差别不是新机制；当窗两关键路径和主对照均已在父版。不用次日另列的 v4 得出本窗结论。 |
| #745 MUX-PLMs | [v1](https://arxiv.org/pdf/2302.12441v1)→[v2](https://arxiv.org/pdf/2302.12441v2)，同名表 2 及吞吐附录 | 表重组，DistilBERT 与两个 MUX 被保留的评分同前版；新版正文的 QQP 高约两点与表中 90.4 对 88.5 一致，QNLI 则低 1.0。保留局部混合结果，不以表重组作为新实验；不同论文的训练预算未配平。 |
| #808 POPE | [v1](https://arxiv.org/pdf/2305.10355v1)→[v2](https://arxiv.org/pdf/2305.10355v2)，§3–4、CHAIR／POPE 对照 | 两版已有对象共现失效、采样和提示稳定性，位置与排印改变不重复计。 |
| #829 Visual Tokenizer | [v1](https://arxiv.org/pdf/2305.12223v1)→[v2](https://arxiv.org/pdf/2305.12223v2)，图 2、核心表与项目链接 | 格式、引用次序及插图打包变化，没有新增训练或预算对照；首发在本切片前一日报单独判断。 |
| #847 DDPO | [v1](https://arxiv.org/pdf/2305.13301v1)→[v2](https://arxiv.org/pdf/2305.13301v2)，§3–5 | 扩散 denoising 轨迹作 RL、两种估计与受测目标已经在 v1；v2 排印差分未显示需要重审的新结论。 |
| #648 MemBART | [v1](https://arxiv.org/pdf/2209.07634v1)→[v2](https://arxiv.org/pdf/2209.07634v2)，v1 Limitations、附录 E 与 v2 表 3/5/8、附录 E | v2 去掉初步人评不显著的披露和梯度重放伪代码，保留增加参数及回传跨度的记录；未给代替人评。采版本披露的限制，不改模型算法。 |
| #705 MM-SHAP | [v1](https://arxiv.org/pdf/2212.08158v1)→[v2](https://arxiv.org/pdf/2212.08158v2)，§4.4 与 Fig. 1 两版均实看图 | v1 段落把 foil 中 keyboard 的 ALBEF、CLIP 贡献方向写反，v2 更正；图中 CLIP 为蓝、ALBEF 为红。§4.5 的 LXMERT 去模态数值原版已有；不把更正当新 benchmark 或因果解释。 |
| #811 Masked LM Scoring | [v1](https://arxiv.org/pdf/2305.10588v1)→[v2](https://arxiv.org/pdf/2305.10588v2)，词内从左到右掩码、比较图和长度附录 | 数式换行和浮动体重排，方法和对照未见差额，不重计。 |
| #812 E2WM | [v1](https://arxiv.org/pdf/2305.10626v1)→[v2](https://arxiv.org/pdf/2305.10626v2)，新附录结果表 6–8 | §3–4 的既有实验不重计；v2 新给结果分母/明细，证实某些益处与两 supporting facts 的退步共存，保披露的边界、限善意虚拟日常活动。 |
| #836 GAOKAO | [v1](https://arxiv.org/pdf/2305.12474v1)→[v2](https://arxiv.org/pdf/2305.12474v2)，相同四页正文、作者栏 | 当窗只增作者与版本标；不改 v1 的本项目排除。 |
| #843 GPT-SW3 | [v1](https://arxiv.org/pdf/2305.12987v1)→[v2](https://arxiv.org/pdf/2305.12987v2)，指令数据来源及方法 | OpenAssistant 引用补齐及致谢邻文修改，北欧语料、配置和评价未见新差额。 |
| #846 VideoLLM | [v1](https://arxiv.org/pdf/2305.13292v1)→[v2](https://arxiv.org/pdf/2305.13292v2)，§4、表 3–6 | 相同普通视频输入处理和表；新增 VisionLLM 引用与排印不是版本级新对照；前日首发另作去留。 |

另读 [Variational Inference with Coverage Guarantees exact-v1](https://arxiv.org/abs/2305.14275v1) 完整题摘。可校准边缘覆盖是仿真后验区域的实际数学增量，并非一般条件覆盖；题摘未把这类后验对象接到本项目 LLM/训练推理的设计或验收条件，不以其科学应用场景扩范围。记为方法学边缘排除，不因此否定其他普通校准方法。

作者停点：第一组经[非作者准入](ADMISSION_INDEPENDENT.md)校准，十二项 New 及一项 Google 已按确版必要证据与实际 Books 判断写入[日报 §3–4](../../25/README.md#3-候选与判断)。MMS 原榜版本身份成立，但未证实在本窗首次增加可分离的技术正文，不计为第十四项；Dreams 原文自述整合已有想法，不需继续追日期。#62 排除综述，#269 保留领域训练与公平特定设置、不当作通用 LoRA 机制。十六项具名修订对比产生七项确版差额并入稿、九项保留父子版排除。继续主题限定的 New/Cross 与未裁版本、整日独立复核；已试机构入口按实证条件定点重开，不按空 CDX 写零。未计该日为验收。

## 首批 Books 写前请求

- [Sophia v1](https://arxiv.org/pdf/2305.14342v1) §2.2–2.3、算法 3、§3 图 4–5 与表 1；只请求 [Ch28「一次 training step 的状态流」](../../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流)中现有曲率尺度段之后、AdamS 段之前的一段。已读真实相邻段：已有块尺度与 AdamW 梯度平方不是曲率，尚无低频刷新对角估计加逐坐标截断的联动。Hessian-vector 估计与使用采样标签的 generalized Gauss–Newton 代理须分开；平滑状态、正分母下限、曲率刷新频率和按坐标的比率上限各有职责，截断不是整体 gradient-norm clipping。770M BF16/A100 表 1 的 AdamW/Sophia-H/Sophia-G 为 3.25/3.40/3.42 秒每步；达同验证 loss 的步数结果是同一作者 GPT-2/OpenWebText 实验的另一指标，有限训练 horizon，不是任何模型/硬件的加速或负曲率保证。记录额外状态、刷新与训练全程开销；未获独立 PRE 与共享 owner 确认前不写，写后也须独立 POST。
- [QLoRA](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储) 已有冻结权重、计算精度、量化常数和分页边界；Snowball 对错误前答续写与隔离重问的区别已在 [Ch80](../../../../../books/part-07-agent/80-reflection.md#先分清检查独立性与可见信息)。其余按日报逐项 retain/no change，不随本请求改动。
- 后到：[Sophia PRE](SOPHIA_PRE_INDEPENDENT.md)和[实际 POST](SOPHIA_POST_INDEPENDENT.md)均通过，Ch28 写权已释放；日报已同步，不代整日通过。

## 第二组有界主题与确版停点

- 同窗注册 1,036 与公告 847 ID 交 596，未列公告 440；其中合同 12 类 cs 标签只命中 `2305.14117`，题名实际是儿童语言临床/发展应用的已有表征使用，非本项目技术贡献，不深入且不把注册当公开。对 New/Cross/Replace 实际范围 1–538/539–597/598–847 分别跑模型架构/训练、推理状态、对齐/评价、工程执行、检索/Agent 和多模态同义标题补线索；133/6/49 仅为查找入口，不是完整题摘数或候选数。
- 完整原榜题摘已读的第二组中，#33 cuSync、#66 LMCor、#112 MQ-VAE、#226 NLI 人群分歧、#333 输入相关语法和 #425 PEQA 已按必要节、图表及 Books 判断写入；需要本批独立证据复核。#10 的聚类后自动标注、#25 的专家重标、#27 的词表投影视图、#36 对话游戏诊断、#126 主动澄清、#127 持续跨语言对齐、#160 多语事实、#184 一次模型调用输出多评分维度、#194 reranker prompt 及 #197 自检，等定点准入裁定，不能以已有方向或题名把它们自动接到正在写的结论。#149 的劝说方向不收，不延伸材料；风险条目不进入确版阅读。
- 其余已读完全题摘并取实际 PDF v1，尚未视作证据完成。按实际原榜编号恢复：#84/#96/#144/#155/#157/#173/#185/#217/#237/#242/#255/#288；#305/#308/#326/#338/#350/#375/#385/#407/#416/#429/#431/#436/#447/#453/#467/#473/#485/#486/#492/#514/#519/#526/#529/#530。去重后与已写六项合计 42 个文件，暂存 `/private/tmp/asd-may21-31.cgc63X/2305.<id>v1.may25b.pdf`；带科学/医疗实例的材料若存在独立普通实验，只读后者。若稿内的普通证据不够，则不纳入。Cross #576 已读完整题摘，需裁序列级蒸馏的实际普通 ASR 差额及精确日期，不播放媒体。其余优先恢复的 Replace 为 #599/#656/#658/#662/#680/#686/#697/#702/#707/#744/#763/#804/#807/#815/#817/#823/#844；当前只锁定实际序号，不能推版差。

## cuSync Books 写前请求

- 仅提议 `INFER-TENSORRT-LLM` [Ch49「融合范围与调度粒度都受真实资源约束」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束) 的 llama.cpp Add/RMSNorm 两段之后、block cluster 融合前一段。已有 partial reduction 和同/跨 CTA 的资源依赖，不改它们；补不同 kernels 在不同 streams 下，**producer 能前进**和**consumer 的数据 tile 就绪**是两个独立条件。实际实现 [2305.13450v1 §§IV、VI](https://arxiv.org/pdf/2305.13450v1#page=4) 以有序启动和 tile/row 标记表达依赖，等待 kernel 或受配置约束的替代方案不自动保证任意 CUDA workload 不死锁。细粒度信号与 coarse row 同步交换唤醒/等待；保原 stream 边界同步为回退。只引用 Fig.5c 的 V100 32GB/CUDA 11.2、内核计时不含主机传输的 1.05–1.19×，不推单卡承载 145B、服务时延/SLO 或 TensorRT-LLM 实现了该方法。若现有 tile-graph 仿真已有等价 liveness 规则，请判已有覆盖，暂无所有权或写入。
- 后到：[独立 PRE](CUSYNC_PRE_INDEPENDENT.md)及主协调章位确认后，仅在所述位置实写一段，唯一 `SF-2023-ARXIV-2305-13450`。不纳入速度数值，保原执行顺序和融合回退；相邻段保持。[非作者实际 POST](CUSYNC_POST_INDEPENDENT.md)通过，Ch49 章位释放。
- 交接：Archimedes 已停止本日作者写入，余量交 Lovelace。报告已有 26 个家族：首批 20 与[第二组前 6](SECOND_SIX_INDEPENDENT.md)均已分项独核。Sophia 和 cuSync 已有独立 POST，无须再写书；不代全日终审。

## 接任后的执行顺序

- 仅北京 2023-05-24 来源窗。接任者重新核了两份缓存的原响应哈希、真实 dateline 及逐 ID 同序 847；原公告范围和已核 26 项不重跑。上节的 42 个文件是具名线索，不是必须采用或全文展开的队列。
- New 先裁靠近主线的代表机制与不符合者：#10/#25/#27/#36、#126/#127/#157/#160、#184/#185/#194/#197，随后按证据可比性收束剩余具名线索。采用者只审确版关键机制、必要对照、反向结果和成本；触及风险、科学或医疗的限定为可分离普通良性证据，不采用其它部分。
- Cross #576 作者读回 v1 §§4–5/Table 1：SLURP-6、1% iCaRL replay，加入序列蒸馏的最后意图准确率 62.55→64.82，但平均 WER 32.50 不及 audio-KD 的 32.04。Cross #577 同属本窗同栏，作者读回 v1 §§3–4/Tables 3–5：树莓派 4 的 mel 读数 104.3 和含声码器的波形读数 1.7 是两种阶段，不扩及任意端侧部署。两项当前只记实物证据，需精准日期组合后才入候选表；单 DOI 首尝超时或 HTTP 503，不以此判当日不存在。
- [主协调独立回执](TAIL_CROSS_REPLACE_INDEPENDENT.md)已核 Cross #576 及首九 Replace。#576 的确版公告上下界同属北京 05-24；#658/#662/#680/#686/#702/#707 六个差额及 #576 已写入日报。#599 并非生成扩散；#656 限普通图的新文字澄清、不重计；#697 局部补报告无采用增量。接任作者继续 Cross #577 以及其余八个 Replace #744/#763/#804/#807/#815/#817/#823/#844；采用与撤回按精确事件隔离。
- 首组作者确版已入 [§3–4](../../25/README.md#3-候选与判断)：#36 clembench、#127 Instruct-Align、#157 MixAlign、#217 CoAT、#429 Label Words、#485 Active Learning for ICL。六项各有不同协议反侧，不从一项局部对照启动 Books；请非作者按确版复核此组六项。
- Cross #577 [精确 arXiv v1](https://arxiv.org/abs/2305.13905v1) 提交 `2023-05-23T10:28:41Z`。[同期日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51) 的普通周二公告最早 UTC `05-24T00:00Z`，[精确 DataCite DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.13905) 单条重取成功，`arxiv.content/findable` 登记 `05-24T01:14:24.000Z`。两界同北京 05-24；独立 eess.AS 日榜 CDX 空不改联合判定，不把登记当公共时间。确版两阶段反差已写入日报，待非作者复核。

### 余八个 Replace 的作者判差

定位为当窗原榜事件；所列提交版本用于识别 PDF，不代公开日期。#817 的 v3 提交在首回放以后，本窗只对读 v1→v2。

| 原榜与父子版 | 有界差额 |
| --- | --- |
| #744 [Active Prompting v2](https://arxiv.org/pdf/2302.12246v2)→[v3](https://arxiv.org/pdf/2302.12246v3) | §4/Table 2 新增 text-davinci-003 同底座 CoT 与 Active (D)；不是再创不确定性选样或同人标开销。采用。 |
| #763 [Literary Translation v2](https://arxiv.org/pdf/2304.03245v2)→[v3](https://arxiv.org/pdf/2304.03245v3) | App.E/Table 15 新增自动量尺与同人评配对，另报高置信切片；COMET 全样本表文冲突，按表定位、不给新因果。采用。 |
| #804 [Video to Story v1](https://arxiv.org/pdf/2305.09758v1)→[v2](https://arxiv.org/pdf/2305.09758v2) | §4/Table 2 实加以生成故事训练 RoBERTa 的监督读出，只收普通主题分类；不采与说服或操作有关的材料，非单因素。采用。 |
| #807 [Chain-of-Symbol v1](https://arxiv.org/pdf/2305.10276v1)→[v2](https://arxiv.org/pdf/2305.10276v2) | 新添代码入口，其普通合成规划主表、结果和 token 叙述均在 v1，未证本窗代码首公开或新机制。不重计。 |
| #815 [MetaNER v1](https://arxiv.org/pdf/2305.11038v1)→[v2](https://arxiv.org/pdf/2305.11038v2) | 同方法的确版 Table 1 micro-F1、Table 2 去项、Table 3 微调关系未变，代码引用已有；较大 PDF 不等新模型证据。不重计。 |
| #817 [Instruct2Act v1](https://arxiv.org/pdf/2305.11176v1)→[v2](https://arxiv.org/pdf/2305.11176v2) | 只比普通模拟聚合 Tables 1–6：基线、视觉部件去项和指向输入增益原版已有；新增组织/说明未改变评测分组或同配结果。不采用执行细节，不重计。 |
| #823 [Text-to-SQL v1](https://arxiv.org/pdf/2305.11853v1)→[v2](https://arxiv.org/pdf/2305.11853v2) | Table 1/2 的特定列内容设置发生更正，零样本未归一/归一的相对效应翻转；只核普通评测，不读写操作实例。采用。 |
| #844 [SPARSEFIT v1](https://arxiv.org/pdf/2305.13235v1)→[v2](https://arxiv.org/pdf/2305.13235v2) | 两版 Table 3 人评 181/600 不同分及部分冻结模型对照已在，样本分母、机制和质量限制未变；编辑、引用与编排不重计。 |

### 剩余 New 的定点判差

不再发散检索。以下均回到对应 New 条目与 exact-v1；不是逐条扩扫 538 个正文。已入报告的 12 个 New 分别走非作者复核，#350/#385/#436/#473/#529/#530 已有[后六项独立回执](FOURTH_NEW_LAST6_INDEPENDENT.md)。其余有界队列，只保下表能改变具体设计/评价判断的结论。

| 原榜确版 | 作者采用命题或排除 |
| --- | --- |
| #27 [Attention Dynamic Memory](https://arxiv.org/pdf/2305.13417v1) | 读题摘、词表投影说明及 Limitations；量化依赖 top-k 词重叠、GPT 英文事实集，无人标语义验证，不足以将此可视化当新识别机制。关闭，不否定可视化工具价值。 |
| #84 [NFT](https://arxiv.org/pdf/2305.13546v1) | Theorem 3.1/Table 1：普通 MLP 的层置换等变和已训练权重作为输入不同于训练图像分类器；CIFAR-10 INR 的 63.4 是表值，正文 64.4 不同。只报同类小网权重读出，建议入。 |
| #96 [NoPE 方差](https://arxiv.org/pdf/2305.13571v1) | Lemma 3 的随机、冻结、不同输入及因果掩码；§5 的预训练底层读数不是深层和外推长度证明。建议入，拟覆盖位置来源的分责。 |
| #126 [Proactive Dialogues](https://arxiv.org/pdf/2305.13626v1) | 只采 §4.1/Table 1 普通澄清：同 ChatGPT 零示例时 recall 50.7→87.8、precision 15.1→13.8；不能以更爱追问代正确提问。不采用劝说、谈判实例。建议入。 |
| #155 [CODAT](https://arxiv.org/pdf/2305.13667v1) | Table 1 与 App.E：同 WMT14 EN→DE 在 DAT 复跑和加约束间 26.63→27.40 BLEU，但相对自回归吞吐/速度倍率 13.9→10.2（单 A100 batch 1）；不是同费用增益。建议入。 |
| #160 [Polyglot or Not?](https://arxiv.org/pdf/2305.13675v1) | §§3–4 同源英语自动翻译，再按句尾可填词过滤，每语人口不同；§6 确实另逐对限制在英语与另一语的共有事实，排序大致保留。这个反侧削弱无共同人口的解释，却仍不隔离译文、脚本、预训曝光与首目标 token 的概率尺。属既有 counterfactual 评测的扩展，不改通用语言或模型选择约束；[独立排除](FIFTH_NEW_POPPER.md)通过。 |
| #173 [UNIMO-3](https://arxiv.org/pdf/2305.13697v1) | §§3–4/Tables 1、4：门控跨深度视觉/文字读入是架构替代。CIFAR 线性读出 94.42 是 UNIMO-3 路径追加 VLP 后，94.69 是已预训练的原 CLIP-ViT-B-224/16 在本项追加 VLP 前；不说 CLIP 从未图文预训练。无同配置单独隔离 gate，只收替代与单模态反侧。 |
| #185 [Known-Unknowns](https://arxiv.org/pdf/2305.13712v1) | §5/Table 4 同 1,200 人口，GPT-4 self-ask recall .542→.954、精度 .819→.578、accuracy .711→.629；不是判断未知能力全面升降。建议入。 |
| #194 [Co-Prompt](https://arxiv.org/pdf/2305.13729v1) | §§3–4/Tables 2–3：离线搜重排提示不改底座、候选池不变，跨搜索种子/生成器效果不单调；不从零样本重排推免检索监督。建议入。 |
| #237 [NORM](https://arxiv.org/pdf/2305.13803v1) | [ICLR 官方报告条目](https://iclr.cc/virtual/2023/poster/11985)与 v1 同四作者、N-to-one 双线性映射与 ImageNet 72.14/74.26/68.03；[会期 05-01–05](https://www.iclr.cc/Conferences/2023)已早于本窗。只证该技术已在更早会议呈现，不证明 PDF 精确发布时刻、逐字相同或 06-03 视频开放时刻。论坛挑战不重试，按[独立排除](FIFTH_NEW_POPPER.md)闭合；只在找到当窗独立的新技术差额时重开。 |
| #242 [MosaiCLIP](https://arxiv.org/pdf/2305.13812v1) | Tables 4–5 同数据的关系、属性胜，顺序反侧。只收文本图结构提供粗细对齐目标，不称为真实图像场景图或通用组合。建议入。 |
| #255 [Control-A-Video](https://arxiv.org/pdf/2305.13840v1) | §§3–4/Table 1：结构约束、跨帧一致、文本对齐是三种评价；20 个深度条件片段的深度误差更小并不使人评文本全胜。保首帧与长序列无保证，建议入。 |
| #308 [Attention Map Control](https://arxiv.org/pdf/2305.13921v1) | Tables 1–2：训练 BoxNet 的控制路径与 #144 冻结语言布局不同，固定种子去项及属性绑定可实测。建议入，不推成熟模型闭环控制。 |
| #338 [Knowledge Invariance](https://arxiv.org/pdf/2305.13981v1) | §4/Table 2：只采普通 OpenIE 对同语义表达组的验收，整体 F1 和组内最差行为不能互代；不同测试集的差额非同题干预。建议入。 |
| #431 [Diffusion Prediction-Correction](https://arxiv.org/pdf/2305.14164v1) | §§4–6/Theorem 4.1：有限正向时间的 W2 界仍需修正阶段、积分 score 误差、终点矩条件与早停；不把有限时间当计算便宜或离散采样保证。建议入。 |
| #486 [SEEDS](https://arxiv.org/pdf/2305.14267v1) | §§3–5/Table 1：同冻底座最低 FID 及对应 NFE，CIFAR 与 FFHQ 相对结论方向不同；离散近似的误差假设不等真实墙时。建议入。 |
| #492 [Weakly-Supervised Visual Relations](https://arxiv.org/pdf/2305.14281v1) | §§2–4/Table 1：固定 13M 图像的两套底座分别加关系监督，细关系改善与粗检索有反向。建议入，单独于 #242 的文本图解构。 |

[核心四项](FIFTH_NEW_CORE_INDEPENDENT.md)、[Sagan 六项](FIFTH_NEW_SAGAN.md)、[Popper 四项与两个排除](FIFTH_NEW_POPPER.md)已按回执落盘。#96 的随机方差信号不同于 Ch13 人工起始标记的确定性均值，但没有隔离自然任务依赖，不能改变现有位置接口和目标长度实测要求，故仅报告、不请求 Books。

[最后五项独立回执](LAST_NEW_COORD_INDEPENDENT.md)确认 #197 只在错误前提人群测防护、无正常请求误拒分母；#305 限 TOP/QDMR；#514/#519 限普通数学/QA 的接口和反馈比较；#526 只采固定首帧定性反例与替代接口，不将其写成长窗口量化保证。均已落 §3–4。

## 作者来源停止及最后六个 New

- 只覆盖北京时间 2023-05-24；[两份官方原榜回放](#arxiv-原榜及边界)分别实见同序的 538 New、59 Cross、250 Replace，共 847 个 ID，页脚 1–847/847。实际标题补检的 133/6/49 是主线同义词命中和具名查漏，不是读过的完整摘要数、全文数或候选数。主题限 CL/LG/AI 的模型/训练/对齐/评测、DC/AR/PL/OS/PF 的 GPU 执行和推理控制、CV/RO 的多模态表示与生成、IR/MA 的召回与 Agent；不扩大到跨学科类别或风险操作。遇到语义相关材料才读完整题摘；仅采用者或有实质信号的排除才打开受影响确版正文。
- New 停在实际 1–538 的主题标题补检及[分组确版记录](#剩余-new-的定点判差)，Cross 停在 539–597 的主题补检与 #576/#577 的确版/日期联合核验。Replace 停在 598–847 的标题信号与 33 个具名事件：其中 32 对有受影响前后版，采用 17、关闭 15；另 #599 看题摘确认不是生成扩散而关闭，不扩读领域。1,036 个登记、与榜相交 596 个，只作身份和漏项发现，不替代原榜公开日期或全量覆盖。本次 arXiv 公告日期仍为北京时间 05-24，不断言其它渠道首发。
- [Beauvoir 最后六项独立回执](LAST_NEW_BEAUVOIR.md)的五项已入日报：#375 CoT Collection 的 3B 直接读出反侧、#407 COSP 的同路径数与 GSM8K 反退、#416 Dr. ICL 的标签库/近同题及少量示例下的边际和退步、#447 Goat 的逐位/整串与长度外推、#453 Skill-KNN 的测试时改写成本和聚合反侧。#467 UltraChat 只留合成轮次、角色漂移及数据资产线索：角色提示与事后过滤同启，缺同配置独立去项；Table 9 是成品推理提示，不是制备阶段的对照。仅在有可判角色漂移的去项、同底座同量训练或等价原件时定点重开，不进候选、正面证据或 Books。
- #84 的证据按同框架 NFN→NFT 45.4→63.4、另一 NFN 46.6 和正文 64.4 冲突分开；#338 的 23.43 是 P 降幅而非 F1，按组内最低 F1 同一句的 P/R/F1 重建解释。两项只深入受影响的确版证据，原评分与仅报告处置不变。
- 机构检查按[实际日期入口](#机构日期与下次恢复)和[日报 §2/§5](../../25/README.md#2-来源覆盖)停止。Feed、新闻切片、可见精选与单仓分支不是整机构档案；Anthropic Circuits 与 MMS 只保具名日期问题，不能支撑本窗采用或 Coverage 无遗漏。暂停的 Hunyuan 未访问。60 New、2 Cross、1 机构首次家族与 17 Replace 已通过[日级独立验收](FINAL_INDEPENDENT.md)，含两次实际 Books POST；仅按 §5 的外部条件定点重开。
