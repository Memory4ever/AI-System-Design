# 2023-05-26 日报：作者首批校准包

## 来源窗与 arXiv 证据

- 北京 05-25，UTC `[2023-05-24T16:00:00Z, 2023-05-25T16:00:00Z)`。[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230525&to=20230525&filter=statuscode%3A200&output=json&fl=timestamp,digest)实读 [01:12:53 UTC](https://web.archive.org/web/20230525011253id_/https://arxiv.org/list/cs/new)和 [15:39:32 UTC](https://web.archive.org/web/20230525153932id_/http://arxiv.org/list/cs/new)原榜，二者 `announced Thu, 25 May 23`，New 1–614、Cross 615–691、Replace 692–968；有序 ID 完全相同且唯一 968，1–968/968，页上限 2000。两份原响应同为 1,973,211 字节和 SHA-256 `2bfb3bd25acb2d61841debc6a6dfaf92cac521eaf27df01715cd7ae22c0200d7`。
- [同窗 DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-05-24T16%3A00%3A00Z%20TO%202023-05-25T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)原始协调缓存 1,060 项、4 页，按论文主题做补找，只作线索。分类与查询边界：CL/LG/AI 的模型架构、训练、上下文、生成、可靠评价和工具；DC/AR/PL/OS/PF 的执行与压缩；CV/RO 的跨模态表示、图像生成、物理动作；IR/MA 的检索、外部证据与协作。不同分区不按同一首公开语义拼接；以下是读完特定 v1 题摘的首批，而非整榜穷尽。

## 供主协调独立校准

| 原榜与精确 v1 | 原约束、增量与证据待查 | 拟评分与 owner |
| --- | --- | --- |
| #573 [Gorilla](https://arxiv.org/abs/2305.15334v1) | 固定工具名训练不足以应对版本文档变化；API 文档作为推理输入做测试时适配，需核 AST 匹配、异常参数、目录变化、检索召回及普通善意工具执行。 | 3+2+2=7；`AGENT-TOOL-CALLING` Ch78 已引用来源，优先读实际论点而非重复写。 |
| #138 [ALCE](https://arxiv.org/abs/2305.14627v1) | 检索后引用不是自动可证，作者独立报告答案正确、流畅和引用支持/完整性，含最佳系统仍缺完整引文支持的反证；查人审与蕴含 scorer 相关性的任务范围。 | 3+2+2=7；`AGENT-RAG` Ch76，评价量尺本身需判断是否已覆盖。 |
| #256 [MQuAKE](https://arxiv.org/abs/2305.14795v1) | 单跳读回编辑不证明相关事实正确传播；用依赖编辑后的多跳询问对照参数编辑与外置编辑/迭代查询。 | 3+2+2=7；`AGENT-RAG` Ch76，检索的编辑消费与训练参数改写明确分开。 |
| #376 [RAP](https://arxiv.org/abs/2305.14992v1) | 让模型分别提出动作和模拟状态，再搜索、对比常规 CoT/自洽，需核模型预测和可信环境状态、任务 rollout 与调用预算。只看善意规划/数学示例。 | 3+2+2=7；`AGENT-PLANNING` Ch79，不把无外部动力学校验的 planner 授权为物理 World Model。 |
| #153 [Barkour](https://arxiv.org/abs/2305.14654v1) | 实物障碍串联时不能只测单项成功和最高速度，统一赛道、重复恢复实测支持比较专用策略切换与统一 student。只保民用测试、失败和测量结构。 | 2+2+2=6；`MULTIMODAL-EMBODIED-VLA` Ch26。 |
| #250 [AutoCompressors](https://arxiv.org/abs/2305.14788v1) | 不从 token 历史中扩大窗口硬解，学习分段摘要向量及可预计算读口；核受限 OPT 困惑度、ICL 与检索任务，控制训练/索引费用和摘要遗漏。 | 3+2+2=7；`MODEL-LONG-CONTEXT` Ch22。 |
| #192 [Flan-MoE](https://arxiv.org/abs/2305.14705v1) | 仅下游调优可能让同活跃 FLOPs 的 MoE 落后，插入多任务指令阶段改善泛化；查 pretraining、被比较的 dense/MoE 预算同配，不把 FLOPs 含义当线上耗费。 | 2+2+2=6；`MODEL-MOE` Ch21。 |
| #219 [Context-aware Decoding](https://arxiv.org/abs/2305.14739v1) | 文本条件与无条件 logits 的对比分离输入证据支持和参数先验；核与条件来源、beta、第二路推理预算绑定，避免把任何上下文当事实。 | 2+2+2=6；`MODEL-SAMPLING` Ch20。 |
| #538 [Revisiting Parallel Context Windows](https://arxiv.org/abs/2305.15262v1) | 在长上下文集成里加入更简单的加权结果基线，并报告多跳 CoT 的误读/错误推理反例，不将单任务分类提升当真正跨窗口联合推理。 | 3+2+2=7；`MODEL-LONG-CONTEXT` Ch22。 |
| #297 [Pre-RMSNorm and Pre-CRMSNorm](https://arxiv.org/abs/2305.14858v1) | 在 pre-LN 残差流中表示可重参数化，并验证等价论证、前提与运行配置，不能套到所有后归一化 Transformer 或意义不同的 checkpoint。 | 3+2+2=7；`MODEL-TRANSFORMER-LAYER` Ch17。 |
| #363 [Just Ask for Calibration](https://arxiv.org/abs/2305.14975v1) | RLHF 模型的语言化分数和输出条件概率并非一尺度；比较相同任务及 prompt、温度变换、ECE 与何时可弃权。 | 3+2+2=7；`PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| #581 [READ](https://arxiv.org/abs/2305.15348v1) | 用骨干旁路的 RNN 保留激活读口、不给主干反向，比只降低可训练权重更接近内存问题；区分 setup、训练能耗和最终任务。 | 2+2+2=6；`TRAIN-LORA` Ch30 的 PEFT 对比边界。 |
| #540 [WTA-CRS](https://arxiv.org/abs/2305.15265v1) | 采样激活近似求梯度而非减少参数，检查无偏条件、估计方差、峰值和相同 batch 对照；不认定更大可用 batch 自动净收益。 | 3+2+2=7；`TRAIN-DISTRIBUTED-TRAINING` Ch36，训练生命周期涉及激活保留。 |

完整题摘已审拟排除样本：#163 [Diffusion Models in NLP: A Survey](https://arxiv.org/abs/2305.14671v1)是文献归纳和研究方向，不给新增可比较证据；#387 [Sentiment Analysis Reality Check](https://arxiv.org/abs/2305.15005v1)任务内有重要负结果，但若研究问题只在情感分析标注与任务难度，应排出当前主线，待非作者确认是否存在跨任务的资源变化对照。其他已读 v1 有 #206 BLIP-Diffusion、#234 UniChart、#299 teacher-free truncated distillation、#350 adaptive IIR、#399 EmbodiedGPT、#420 causal activation arithmetic、#605 LayoutGPT、#186 递归求解、#276 ICL 语义非符号、#369 LAraBench、#441 frozen reading；不因首批集中核工作负载就宣布这些不入选，继续按各自实际贡献复核。

## 机构定点与恢复

- Google Atom [精确窗](https://blog.research.google/feeds/posts/default?published-min=2023-05-24T16%3A00%3A00Z&published-max=2023-05-25T16%3A00%3A00Z&max-results=50)缓存 `totalResults=0`；不是 Google Publications 或 DeepMind 无事件。DeepMind [风险预警](https://deepmind.google/blog/an-early-warning-system-for-novel-ai-risks/)标题和公开摘要只到非操作性评价框架；[近窗 CDX](https://web.archive.org/cdx/search/cdx?url=www.deepmind.com%2Fblog%2Fan-early-warning-system-for-novel-ai-risks&from=20230525&to=20230527&filter=statuscode%3A200&output=json&fl=timestamp,original)首获 05-25 17:20:18 UTC 越过窗口。对相关双用细节不追读，不把捕获或日期标签设精确公开时刻。
- OpenAI [Democratic inputs to AI](https://openai.com/index/democratic-inputs-to-ai/)原 RSS `Thu, 25 May 2023 07:00:00 GMT`，阅读资助征集、决策目的及初期非约束性边界。材料是征集与治理实验议程，无可复查的已部署模型或系统变更结果，不按发布标题制造候选。站点时期旧域 [CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2Fdemocratic-inputs-to-ai&from=20230525&to=20230527&filter=statuscode%3A200&output=json&fl=timestamp,original)零响应项不等原文全站缺失。
- Seed [2023 公开年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四组 11/0/0/0，终页；英文论文 ID 18 的 `PublishDate=1684944000000` 对应北京 05-25 00:00，指向 [Efficient Neural Music Generation](https://seed.bytedance.com/en/public_papers/efficient-neural-music-generation)，不以该年档的页面字段证明确版论文之前已可公开读。原 [2305.15719v1](https://arxiv.org/abs/2305.15719v1) `Submitted=Thu, 25 May 2023 05:02:35 UTC`，按纽约周三 14:00 到周四 14:00 时槽得周四晚，精确 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.15719) `registered=2023-05-26T01:04:44.000Z`，`arxiv.content` / `findable`，公告日包络为北京 05-26，且不在本窗 arXiv 旧榜。该家族的通用层次音频解码设计暂待查相同时期作者正文，年档入窗与论文首发年份是两套证据；不抓取、播放或重建音频样本。若具时早稿证明本日直接公开，再走本日的文本机制准入；否则 arXiv 原件仅在北京 05-26 真实窗处理。
- Meta [Newsroom 日窗外围](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-24T00:00:00&before=2023-05-26T23:59:59&per_page=100&_fields=link,date,date_gmt,title) `[]`；[FAIR 精确 CDX](https://web.archive.org/cdx/search/cdx?url=ai.facebook.com%2Fresearch%2F&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)只得 [05-24 06:05:53Z](https://web.archive.org/web/20230524060553id_/https://ai.facebook.com/research/)近邻。已解压后读原页 Research - Meta AI，精选文献为 NLLB/LLaMA 等、不是发布日级目录，且捕获早于本窗；不推断本窗零。
- [ChatGLM 日期页](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-24&until=2023-05-26)和 [ERNIE develop 日期页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-24&until=2023-05-26)重试真实 HTTP 200。前者 `commitsRefRoute.commitGroups` 全部四个时间戳均为北京 05-24，严格本窗 05-25 零；后者 `commitGroups=[]`。只限所查分支，不替代机构同期目录。
- Anthropic [Research 精确日段 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)索引实际为空，后邻 05-27 真榜不当本日目录；Google [Publications 精确同段 CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)命中 05-26 22:28:36 UTC 页（窗外），不能代 Atom 所缺的当日出版数据。可恢复有日期行的同期技术目录及确版一方文档，不把索引和日期标签当已读日覆盖。
- 补检按 UTC 05-24～05-26 切片、URL 精确匹配、过滤 200：[Qwen 博客](https://web.archive.org/cdx/search/cdx?url=qwenlm.github.io%2F&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)与[阿里云发布页](https://web.archive.org/cdx/search/cdx?url=alibabacloud.com%2Fen%2Fpress-room%2F&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)；[DeepSeek 官方](https://web.archive.org/cdx/search/cdx?url=deepseek.com%2F&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)及其[模型仓](https://web.archive.org/cdx/search/cdx?url=github.com%2Fdeepseek-ai%2FDeepSeek-LLM&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)；[Kimi Blog](https://web.archive.org/cdx/search/cdx?url=platform.kimi.com%2Fblog&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)、[旧域](https://web.archive.org/cdx/search/cdx?url=platform.moonshot.cn%2Fblog&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)及[Moonshot 仓](https://web.archive.org/cdx/search/cdx?url=github.com%2FMoonshotAI&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)；MiniMax [中文](https://web.archive.org/cdx/search/cdx?url=minimaxi.com%2Fblog&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)、[英文](https://web.archive.org/cdx/search/cdx?url=minimax.io%2Fblog&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)与[旧站](https://web.archive.org/cdx/search/cdx?url=minimax.chat%2F&matchType=exact&from=20230524&to=20230526&filter=statuscode%3A200&output=json)。十个查询真实 HTTP 200、空 JSON，不是完整历史目录，也不据此判断四家机构尚不存在。

## 本窗具名确版修订

以下从两份同 dateline 原榜的 Replace 定点。版本从其历史记录交叉绑定为该榜本次事件，不从提交时刻推出北京时间公告日。

| 原榜材料 | 父版与当窗版本，定点看什么 |
| --- | --- |
| #725 Step-aware Verifier | [v2](https://arxiv.org/pdf/2206.02336v2)已有步骤感知与表 6；[v3](https://arxiv.org/pdf/2206.02336v3) §6.3、图 5/6 新增筛选结果的人类步骤评价，正确组的多余步骤更少、错误组并非都改善，code-davinci-002 的 GSM8K 终答在原表仍从 82.3 到 81.5。保留新证据及反侧。 |
| #788 Length Extrapolation | [v1](https://arxiv.org/pdf/2212.10356v1)表 3 将两分支训练窗扩到 1024 时，只恢复显式窗口，shifted ALiBi 仍失稳；[v2](https://arxiv.org/pdf/2212.10356v2)表 2 加到 2048 后的特定 shifted ALiBi 对照，数值趋稳不等能用所有历史。保留。 |
| #873 Chameleon | [v1](https://arxiv.org/pdf/2304.09842v1)已有工具程序框架和总表；[v2](https://arxiv.org/pdf/2304.09842v2)表 5 新增逐模块失效的两个任务对照。仅良性常识/表格题，不把禁用某模块当多条件开放系统中不可替代的因果。 |
| #911 DoReMi | [v1](https://arxiv.org/pdf/2305.10429v1)已实际比较小代理规模与下游；[v2](https://arxiv.org/pdf/2305.10429v2)附录图 8／表 8 新披露训练中轨迹及 280M/1B 代理所得 Pile 域权重，Web 主域的身份反转。保留算法选择边界，不当作新方法或推荐通用配方。 |
| #766 Dynamic Token Pooling | [v1](https://arxiv.org/pdf/2211.09761v1)附录 A 与 [v2](https://arxiv.org/pdf/2211.09761v2)正文表 2 都有 text8 均值 pooling/最后 token 比较且数值相同；不能把移入正文当新消融。 |
| #785 Self-Verification | [v3](https://arxiv.org/pdf/2212.09561v3)→[v4](https://arxiv.org/pdf/2212.09561v4) 已对读表 1 与附录 A：SC/PAL 新结果是前一榜 v3；v4 迁了提示段、删研究材料可复现性的说明文字，未据此宣称代码撤回、指标更新或验证机制改变。 |
| #809 REPLUG | [v3](https://arxiv.org/pdf/2301.12652v3)→[v4](https://arxiv.org/pdf/2301.12652v4)，§§3–4 关键加权与 KL 训练、核心表同；归一文本差为版本页眉，不重复计旧方法。 |
| #956 Grammar-based Decoding | [v1](https://arxiv.org/pdf/2305.13971v1)→[v2](https://arxiv.org/pdf/2305.13971v2)，表 1–3 与讨论：核心约束、长度归一消融已在父版；新增微调比较是定性讨论，作者明说无系统评测，不当作新的净成本证据。 |
| #706 DSEE | [v2](https://arxiv.org/pdf/2111.00160v2)→[v3](https://arxiv.org/pdf/2111.00160v3)，新增表 12/13 的适配尺寸和同底座的 MAM 对比，名义参数比例不推出实际稀疏吞吐。 |
| #786 MatCha | [v1](https://arxiv.org/pdf/2212.09662v1)→[v2](https://arxiv.org/pdf/2212.09662v2)，§5.2／图 2 的 ChartQA 手工任务分项揭示图表属性落后于 PaLI，另抽错误而非同一分母；保反证。 |
| #792 DePlot | [v1](https://arxiv.org/pdf/2212.10505v1)→[v2](https://arxiv.org/pdf/2212.10505v2)，RMSF1 方法早已在 v1，v2 §3 表 1 新有人评相关性，并用表 5/7 保留跨数据、丢失颜色的失败面；保披露。 |
| #811 Shortcut DDPM | [v2](https://arxiv.org/pdf/2301.13362v2)→[v3](https://arxiv.org/pdf/2301.13362v3)，附录 E 新增 DDIM 系列的等 NFE 实测，需区分附加训练、过程和实际硬件。 |
| #913 TextDiffuser | [v1](https://arxiv.org/pdf/2305.10855v1)→[v2](https://arxiv.org/pdf/2305.10855v2)，已有 VAE 小字失败，v2 附录 Q 新披露长文本布局阶段失败，不能靠换后端采样器补上未正确编码的字序。 |
| #967 ChatCoT | [v1](https://arxiv.org/pdf/2305.14323v1)→[v2](https://arxiv.org/pdf/2305.14323v2)，普通题的工具框架、消融和开销已有，两版定位仅页内排版、分段与结尾次序变化，不重计。 |
| #784 Decoder Tuning | [v1](https://arxiv.org/pdf/2212.08408v1)→[v2](https://arxiv.org/pdf/2212.08408v2)，旧 T5 对照不重计，新 §5.2/Table 6 的 CPM-Bee 和 App.B/Fig.5 的情感任务迁移提供有界跨底座/任务证据，入稿。 |
| #789 Dense Retrieval over Vocabulary | [v1](https://arxiv.org/pdf/2212.10380v1)→[v2](https://arxiv.org/pdf/2212.10380v2)，v1 Table 3 的五个 QA top-20 保持原值；v2 增 Fig.3 训练前后投影的共享词覆盖与 Table 3/9 BEIR、MTEB，区分诊断与因果，入稿。 |
| #916 UniWeb | [v1](https://arxiv.org/pdf/2305.10998v1)→[v2](https://arxiv.org/pdf/2305.10998v2)，§4、核心 Table 2–4 与后移的实时 QA Table 8 对照均已有；v2 从待发布改成链接但不能认证 artifact。官方 [仓元数据](https://api.github.com/repos/RUCAIBox/UniWeb) `created_at=2023-05-24T08:35:48Z`，当时最后 [commit tree](https://api.github.com/repos/RUCAIBox/UniWeb/git/trees/0545ae6aba56fd78b66af5b88fc5f9eca0b976d6?recursive=1)只有 README，[确切 blob](https://api.github.com/repos/RUCAIBox/UniWeb/git/blobs/01fac57fe8627872aa0eb4885c5620be759794ed)写代码数据即将发布；[后窗 commits 查询](https://api.github.com/repos/RUCAIBox/UniWeb/commits?since=2023-05-25T16%3A00%3A00Z&per_page=6)与仓 [Releases](https://api.github.com/repos/RUCAIBox/UniWeb/releases?per_page=5)空。不由当前主支或正文声明证完整上传历史；版本无新实验，不收未验证 artifact。 |
| #919 Program Semantics | [v1](https://arxiv.org/pdf/2305.11169v1)→[v2](https://arxiv.org/pdf/2305.11169v2)，两个主图已有；v2 App.B 的替代标签置换、前后状态与 trace 深度分层，入稿且只在善意合成网格。 |
| #938 Knowledge Clash | [v1](https://arxiv.org/pdf/2305.13300v1)→[v2](https://arxiv.org/pdf/2305.13300v2)，题名从 Conflicts 到 Clashes，§4.1 图 3 单源和 §4.2–4.3 的顺序、数量与干扰对照依旧，图注和模型出处补精；不重计原有反证。 |
| #944 Flover | [v1](https://arxiv.org/pdf/2305.13484v1)→[v2](https://arxiv.org/pdf/2305.13484v2)，两份都是 11 页，逐页文本差异只为首面 arXiv stamp，解压内容流也仅首面不同、XObject 原流逐页散列相同。已有跨步合批、内存布局及性能表不能重计；不借当前 v3 内容。 |

Cross 初筛补例：#642 [Discriminative calibration](https://arxiv.org/abs/2305.14593v1)完整题摘是仿真贝叶斯计算的分类分辨率量尺，未见本窗给本项目模型推理/系统接口新增作用。#689 [Diffusion ODE for SR](https://arxiv.org/abs/2305.15357v1)确版完整摘要提出在受限图像超分辨率改变采样端点，可作为有界待校准：须验同一退化条件、同一训练模型和相同采样预算是否支持与现有求解器的分离对照。精确 v1 提交 `2023-05-24T17:09:54Z`（纽约当日截止前），同期名义最早时刻 `2023-05-25T00:00:00Z`，[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.15357)登记 `2023-05-25T01:21:33.000Z`、`findable`、`arxiv.content`，组合公告包络全部在北京 05-25；Cross 本身不证明首发，注册不等公开时刻。不按无关排除，也未直接批准通用采样。

作者停点：[首批非作者准入](ADMISSION_INDEPENDENT.md)已确认十三项 New 和 #689 Cross，十四项已在[日报 §3–4](../../26/README.md#3-候选与判断)记必要证据和 Books 判断。#163 为综述，#387 保留权限不同的受限负向对照，不把任务特定小监督模型与 ICL 差异判作同监督预算或通用模型机制。十九对具名修订产生十二项确版证据并已入稿，七项关闭为非重要差额；按前述有界分类覆盖继续补检与独立复核，不将归并到的 26 项充全日总数，未做整日或 Books 代签。

## 首批 Books 写前请求

- [Pre-CRMSNorm exact v1](https://arxiv.org/pdf/2305.14858v1) §3.1–3.3/Fig. 2/Eq. 6 与 §4.1：只请求 [Ch17「Norm 的代数约束与转换边界」](../../../../../books/part-02-model/17-transformer-layer.md#norm-的代数约束与转换边界)现有 `P=I−11ᵀ/d` 的 LN→RMS 段之后、冻结标准差替代段之前的一段。现文已有局部仿射折叠及多消费者验证；新增是整个适用 Pre-LN 残差流的零均值子空间如何作为表示合同，最后坐标由其余和确定，分支输入投影吸收重建、输出投影/偏置配合保零均值、最终读出保原约束，而非任意 activation 丢一维。保相同 epsilon/读出、分支/坐标 dropout 及额外消费者；代数函数等价不是直接移植优化器状态、任意模型位等价或免训练等价。ViT 对照中不规则 `d−1` 必须补齐时比 Pre-RMSNorm 更慢，4×A100 训练对照未以不受支持的 shape 证明训练加速；保精度/shape/full-path 校验和原 Pre-LN/未压尺寸回退。不动文件，等独立 PRE 与明确 ownership，写后另做实际 POST。
- Ch22 现文「将原文改为压缩表示」已分别讨论块末连续摘要、增长 slots、离线制备与原文回读；AutoCompressors 的 ICL/PPL 与一次等吞吐反侧留报告。PCW 针对并行窗口分类/多跳的有界反证留报告；当前不申请 Ch22 实际写入，Popper 持有的窄写位置不得触碰。
- 后到：Ch17 [独立 PRE](PRECRMS_PRE_INDEPENDENT.md)后实际写一段，[非作者 POST](PRECRMS_POST_INDEPENDENT.md)通过，写权释放。日报实际处置已同步，不代整日。

## 第二组有界补检与准入

- 重开同一窗 05-25 01:12:53Z 原榜，核真实 614/77/277。New/Cross 范围 #1–691，标题线索结合 cs.CL/LG/AI/CV/RO 与系统、检索和多 Agent 分类：`low-rank`、`CUDA`、`memory efficient`、`transformer`、`long context`、`speculative`、`diffusion`、`quantization`、`instruction tuning`、`language model` 等同义提示筛出 127 条题名线索；不是逐项全文或都判排。另对 #1–968 的 DC/AR/PL/OS/PF、IR/MA 定点补 `memory / kernel / parallel / compiler / tensor / inference / retrieval / evidence / coordination` 等，并对高相关而本轮关键词未命中者补题摘；加核 #944。逐项准入以完整题摘和可改变的具体判断为准，不读取明显越界研究细节。用原 1,060 个登记实体重数与原榜交集 690；不在原榜的 370 个里，原登记 `subjects` 中没有列上述 12 个 cs 分类的项。只说明本窗缓存与分类切片，没有证明没有全学科遗漏；遇个别版本/早稿/日期信号仍须官方精确身份。

以下来自原榜实际 New 的完整题摘，已读题摘，不是证据审阅完成。独立复核聚焦机制边界，不扫 127 个宽线索。基于已校准的第一组，普通 5–6 分只需对比所指必要原件：

| 原榜及精确身份 | 拟准入的具体判断及下一证据点 |
| --- | --- |
| #24 [NeuralMatrix](https://arxiv.org/abs/2305.14405v1) | 让同一 GEMM accelerator 消费近似非线性映射，检验拐点/精度及模型群中反侧；硬件仿真、真实硬件和能效分开。 |
| #60 [NAIL](https://arxiv.org/abs/2305.14499v1) | 先离线学词项表示，再在 CPU 上无 query encoder 打分，核质量降幅、排序候选与索引造价，不从每文档 FLOPs 推整服务。 |
| #86 [Sources of Hallucination on Inference Tasks](https://arxiv.org/abs/2305.14552v1) | 在良性 NLI 分开模型预先记住的事实、词频和当前前提；需要例子身份、持出/污染代理和反事实位，让语料证据不冒充训练日志。 |
| #97 [From Characters to Words](https://arxiv.org/abs/2305.14571v1) | 字符到词的短 encoder 与跨词长 encoder 分摊成本，不同于删词边界；核拼写扰动、语言边界、等训练或参数预算。 |
| #168 [OLSS](https://arxiv.org/abs/2305.14677v1) | 用完整参考轨迹拟合有限步 scheduler 线性可达子空间；分开训练/预制、同 NFE 质量与净耗时，不把作者单图速度抬成服务。 |
| #186 [Can Transformers Learn to Solve Problems Recursively?](https://arxiv.org/abs/2305.14699v1) | 只取善意结构递归，反事实区分学到捷径与在递归深度分布外真能组合；核 91% 所预测的失败子集、分母与任务。 |
| #199 [On the Generalization of Diffusion Model](https://arxiv.org/abs/2305.14712v1) | 普通生成学习：经验最优、训练近似与确定性采样的行为区分；核信息量代理的假设和实际非最近邻证据，不延伸至提取或保护绕过。 |
| #204 [LoL-RL](https://arxiv.org/abs/2305.14718v1) | 固定离线文本上用 advantage 重加权，不把没有在线 rollout 等同没有监督、零估计偏差或通用收益。 |
| #206 [BLIP-Diffusion](https://arxiv.org/abs/2305.14720v1) | 受测普通主体图像，把参考图条件编码与逐主体微调分开；验冻结/重训角色、质量和少步 adaptation 的速度分母。 |
| #233 [Bi-Drop](https://arxiv.org/abs/2305.14760v1) | Dropout 诱导子网络梯度后选择更新参数，区分训练时 gate 与推理稀疏、额外反传与控制。 |
| #234 [UniChart](https://arxiv.org/abs/2305.14761v1) | 结构低层读出与高层图表推断做不同目标，核预训练消融与格式/属性反例，不以三个榜平均证明图表忠实。 |
| #239 [SSD-2](https://arxiv.org/abs/2305.14771v1) | 双向噪声推理允许小/大扩散模型共同改输出，与逐 token 自回归组合不等，查模型训练、共同时间步与实际质量/调用。 |
| #242 [Knowledge Acquisition–Utilization Gap](https://arxiv.org/abs/2305.14775v1) | 对模型自己可探测的信息另构读出任务，隔离“没记住”和“在变化问题中没用上”；查探针资格与 OOD、不同模型试题不能直接混。 |
| #260 [Estimating Capabilities without Labeled Test Data](https://arxiv.org/abs/2305.14802v1) | 将跨任务学出的置信元模型当 ICL 精度代理；“无目标集标签”不是无标签训练，需验留出任务/模型以及 40 个标注样本是准确度估计误差的对照。 |
| #276 [In-Context Semantic Reasoners](https://arxiv.org/abs/2305.14825v1) | 单独改变普通推理内容与自然语义相容性，不能从局部合成语言的反侧判全模型无符号能力。 |
| #299 [Distillation Doesn't Need a Teacher](https://arxiv.org/abs/2305.14864v1) | 截断继承大模型再用 LM loss 续训，对比仍需同时加载在线教师的蒸馏；学生仍来自父权重，同内存与总 token/时间另验。 |
| #326 [PURR](https://arxiv.org/abs/2305.14908v1) | 用合成污染训练小编辑器，仅良性文本的原证据归因，必须区分编辑模型速度、上游检索和保留正确内容。 |
| #327 [World Models for Model-based Planning](https://arxiv.org/abs/2305.14909v1) | 只看家庭/模拟规划，把模型提议域对象、人工/validator 修订和外部 planner 分开。正确性在校准过的域模型内，不是现实授权。 |
| #340 [GRACE](https://arxiv.org/abs/2305.14934v1) | 让独立训练的步骤打分进入候选生成之后的逐步选择，核同 policy、步骤标签与多样性/调用预算，不放行任意计划。 |
| #350 [Adaptive IIR](https://arxiv.org/abs/2305.14952v1) | 低阶输入相关滤波先于注意力，先前块决定系数而不偷看后块；核基准、总路径复杂度、与纯注意力的对照以及状态成本。 |
| #398 [Vocabulary Trimming](https://arxiv.org/abs/2305.15020v1) | 删除词表行而不重训，压的是 embedding/head 资产，改变支持集合；核换分词、匹配旧任务与生成反侧，不等剪 Transformer 主干。 |
| #399 [EmbodiedGPT](https://arxiv.org/abs/2305.15021v1) | 仅普通模拟任务，计划查询返回控制器可消费的特征而非直接控制，核 held-out 任务、视觉基线配平及未见真实状态。 |
| #407 [SmartTrim](https://arxiv.org/abs/2305.15033v1) | 跨模态信号共同裁输入和参数，再自蒸馏；用独立质量/边界与实际 latency 区分 FLOP，而不是以合成节省判部署。 |
| #420 [Arithmetic Causal Mediation](https://arxiv.org/abs/2305.15054v1) | 定位良性算术处理与事实对照在特定干预后的读出变化；需区分相关预测位置、因果干预和完整模型算法。 |
| #437 [CaMeLS](https://arxiv.org/abs/2305.15076v1) | 以一次读取后的问答训练重权小网络，核目标标签权限与持续更新、遗忘和元训练成本，区别于精确外置读取。 |
| #441 [Cream](https://arxiv.org/abs/2305.15080v1) | 面向富文字图像的对比双读口供冻结模型消费，分离图文对齐、OCR/阅读接口和真实任务固定控制。 |
| #454 [Fourier Transformer](https://arxiv.org/abs/2305.15099v1) | 低频裁剪的是 hidden 序列而非选择保留具体原始 token；核 BART 继承后的继续训练、原数据对照及低频遗漏。 |
| #533 [SPECTRON](https://arxiv.org/abs/2305.15255v1) | 只读普通语音论文文字；把 spectrogram 回归与文本接口分开，验证同底座和声学比较，不取样本、不推出身份保护或音频产品能力。 |
| #556 [Iter-RetGen](https://arxiv.org/abs/2305.15294v1) | 用上轮完整回答重定查询，而非每个生成小段交替检索；核轮次、初始 retriever 与错误答案可能引导错误检索。 |
| #580 [SD Complements DINO](https://arxiv.org/abs/2305.15347v1) | 只取普通图像对应：不同表征对空间密度与语义选择的互补，同一近邻量尺核融合反侧而非只换更大模型。 |
| #605 [LayoutGPT](https://arxiv.org/abs/2305.15393v1) | 自然语言经布局中间表示才能送生成，分开数量、位置关系、结构正确与最终图像必然准确；保普通场景。 |

边缘处置：#369 [Arabic AI benchmark](https://arxiv.org/abs/2305.14982v1)与 #387 都是重要局部任务反侧，但不是同监督权限的模型机制对比，保排除理由不泛化。#392 [Bactrian-X](https://arxiv.org/abs/2305.15011v1)所读题摘支持数据资产；需定点确认是否有固定配方的并行监督因素，不将常规 LoRA 部署当贡献。#136 [Self-Checker](https://arxiv.org/abs/2305.14623v1)模块组合有性能不足的负面线索；需核是否有匹配的组件与证据权限对照，否则止于框架应用。#165、#400、#408、#500 和 #175 读完原榜题摘但仍要定点裁条件/数据/架构的单独贡献；#57 读完题摘但现有文字不确定是否配平长度、训练任务与选参；#130 是通用分布式编译展望，#385、#419、#577 是特定形式或任务，当前未暴露本项目的通用接口反证，仅保持此原文题摘判断，不扩大领域。宽榜外不立无关查询，下次只查这些明确待办与当窗具名更版。

已做的必要证据预查（供独立校准，未替后续 §3–4 或整日验收）：

- #24 §4.1/Table 3–4：45nm GEMM accelerator 的 latency/energy 由建模框架估计，i7-11700/RTX 3090Ti/Orin 用功率分析仪；表中 GPU 名称另印作 3900Ti。只记录机制对照，拒绝简单移植摘要的精度上限：SST-2 的 ALBERT FP16 92.50→88.42、INT8 89.76→85.28，而 BERT-Base FP16 92.32→92.32。模型、分段近似及新表资产带来误差和工作集，不授芯片已流片、统一能效或任意 LLM 推理。
- #60 §5.4–5.5/Table 5/Fig. 3：同 BM25 候选重排 BEIR nDCG@10 为 BM25+Contriever .463、BM25+NAIL .465；MS-MARCO .371/.377。全索引穷举结果另列，不能反推整个召回质量/成本。训练语料与方法有混杂，打分 FLOPs 不是实际多租户查询时延；必须计离线写表示/词项及索引驻留和刷新。
- #86 §5/Table 2：LLaMA-65B 的随机前提下错误蕴含，在模型先判假设为真／未判真时为 39.7／20.7，GPT-3.5 41.3／18.8。条件是模型自身的真值判断，不是标准自然幻觉率或确知训练文本；§Limitations 尚有未解释部分。保持普通语义推理对照。
- #97 §4.1–4.2/Tables 2–3：按显式词边界先做词内字符变换再处理词间全局；合成文字扰动也用于微调，不是测试时误拼一项独立因果；SQuAD 只扰动问题不改 context。只取通用任务，避开不适用领域证据；不同分词、人群和完整计算需再验。
- #234 §5.3/Table 5 对照限制为较低 512² 图像的预训练；图元/数据读取和高级问答目标不一起获得单独因果，Table 4 的评价用微调后模型；不把局部人评或 ChartQA 单分数当细节忠实。
- #239 §4.2–4.3/Table 3：在匹配词表的 simplex 空间混合两个模型的分布权重；GPT-3.5-turbo 评分并非人评事实。SSD-2 主模型 factuality 9.34、用户模型混权 .3 时 9.64，全部交给该用户模型 7.26。各尺寸和训练变化使同组权重内的反侧比与 OPT 的跨体系比分更清楚。
- #260 §5.2–5.4/Tables 1–2：七组最佳元模型的 MAE 改善至少约 10%，另五组普通基线更准；oracle 对应人工标注数量的估计误差，不是线上真值质量。训练采样集与部署未标注任务必须分开，平均可比于 40 标签不是逐任务保证。
- #299 §4.3/§5.1/Tables 3–4：同一截断初始化、24 层删 12、用同一后续 C4 20B token，比 LM-only 与 LM+在线 KD。1.1B 档两路均 8×A100 80GB，作者时间约 32/48h（LM-only/KD）；同档 SST-2 .5310/.6112 的反侧不能由平均覆盖，两个学生也弱于原未删 1.1B 在若干任务。无在线教师不等无继承权重或少所有训练费。
- #327 §4/Table 1–2：只取家庭和一般运输规划，家庭 PDDL 的 GPT-4 原始域有 53 个错误；和人工/validator 修正后供外部 planner 的 95% 对照不是裸模型同信息实验。不将可满足已给谓词解释成满足全部现实约束。
- #340 §4/Table 1/Limitations：普通算术任务，LLaMA-7B/GSM8K greedy、20 样本自一致、单路 GRACE 和 GRACE+自一致为 12.9/20.7/16.2/30.9；“单 GRACE 优于自一致”在此不成立。每步验多个候选以及评分器另训练，用合成参考路径的任务也可能有错。
- #350 §4/Table 2 的 64K 合成关联回读，Focus 与 Hyena 都 100；另一个 Focus-H 分支 28.0，Flash Transformer 26.7，别把三者拼成同配方的完胜。同表任务词表 30、两层宽 64；滤波和有限 attention 的实现成本、真实语料和硬件外推另验。

后续最小恢复：先将这些已读确版证据与独立第二批准入对齐；其余具名条目优先核最可能改变去留的一项对照。资源目录、查到的终页和已隔离档案限制不重跑。
