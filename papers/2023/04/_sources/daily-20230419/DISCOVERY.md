# 2023-04-19 Daily：04-18 北京时间首批校准

- 窗 `[2023-04-17T16:00:00Z,2023-04-18T16:00:00Z)`。[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230418&to=20230418&output=json&filter=statuscode:200)实际捕获 `20230418004958` [官方 CS 榜重放](https://web.archive.org/web/20230418004958id_/https://arxiv.org/list/cs/new)取全，[保留原件](20230418.arxiv.20230418004958.html.gz)。三栏头 `Tue, 18 Apr 23`、New 505 / Cross 57 / Replace 320，页首尾 1–882。另一有效索引时间戳 `20230418013232` 请求中途超时，不把不全原件拿来筛。DataCite 当窗已实读元信息 1204 DOI、5 页、注册范围同窗；辅助发现而非公告覆盖。主题限模型/训练、推理/并行、生成/动作、检索/工具及测量；只对安全范围内 12 类可能项读题摘，不把 882 个榜位定义为全审队列。
- OpenAI News RSS 1492 项中 BJT 04-18 无，Google Research Blog [Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-17T16:00:00Z&published-max=2023-04-18T16:00:00Z&max-results=50) total 0。CDX 同时段 `from=20230417160000 & to=20230418155959`，200 filter，limit 12：OpenAI Research `20230418151525` 与 Meta 旧 Publications `20230418061219` 已有精确定位，但均 TLS 回放失败。Anthropic Research/News、Google Publications、DeepMind Research/Blog、Meta 新 Research、Qwen、DeepSeek、Kimi、Z.ai、Seed 当前顶层精确查询 200 空；文心和 MiniMax 中英文端 TLS 错。未将检索结果扩大到全站或全天。同期作者原件、来源菜单与 Books 正文比对仍待补。

## 首批拟准入

均读同期榜完整题摘，以下是非作者准入复核的工作包。

| 材料 | 需要验证的实质变化 | Books 对照 owner |
| --- | --- | --- |
| [2304.07327](https://arxiv.org/abs/2304.07327v1) OpenAssistant Conversations | 只录线性对话难复用对同一前缀的多种偏好，开放树形分支与打分记录；检查样本、标签与模型偏好测试、官方更早发布及多文字人口边界。 | `TRAIN-DATA` Ch27 |
| [2304.07438](https://arxiv.org/abs/2304.07438v1) GeLaTo | 普通 AR 不能有效算复杂词约束下的条件分布；以蒸馏概率模型估计后缀可行质量，不是假称原 LLM 条件分布精确。 | `MODEL-SAMPLING` Ch20 |
| [2304.07493](https://arxiv.org/abs/2304.07493v1) OliVe | 离群值单独打包触发全局索引；牺牲相邻普通值留出局部编码，影响对齐、失真和硬件执行；核作者设备、数量和估算/实测区分。 | `INFER-TENSORRT-LLM` Ch49 量化表示与执行 |
| [2304.07741](https://arxiv.org/abs/2304.07741v1) Canvas | 不只给固定算子选 schedule，在原语层同时搜索算子结构和速度；需核卷积 workload、准确率和搜索个人成本，非基础模型 kernel 泛化。 | `INFER-TENSORRT-LLM` Ch49 的可执行计划 |
| [2304.07854](https://arxiv.org/abs/2304.07854v1) 中文指令模型 | 需要分别观察数量、质量、语言配比、词表和继续预训，不把多变量同时换成唯一收益归因；检查中文/英文评价人群与留出。 | `TRAIN-SFT` Ch29 |
| [2304.08138](https://arxiv.org/abs/2304.08138v1) ToRoDer | 查询后适配不是唯一低噪途径；在 encoder–decoder 预训中让噪声输入与干净词恢复形成约束，需与冻结旧索引的 CAPOT 分开、保干净查询及索引更新成本。 | `AGENT-RAG` Ch76 |
| [2304.08174](https://arxiv.org/abs/2304.08174v1) 多模态解释可靠度 | 流畅解释不是忠实，归因相似、充分性与完备性可能互不相关，核实际机制干预的识别对象，不从代理一致批准内部推理。 | `PLATFORM-EVALUATION-SYSTEM` Ch66 |
| [2304.08244](https://arxiv.org/abs/2304.08244v1) API-Bank | 工具参数与调用顺序、检索与多步规划要分别验，不把答对问题当执行成功。证据限普通 benign API，不涉及漏洞利用。 | `AGENT-TOOL-CALLING` Ch78 |
| [2304.08460](https://arxiv.org/abs/2304.08460v1) LongForm | 与全合成回答相反，保人写的长文并由模型给文档反向构造指令；核训练预算、语料来源、维持指令相关性与跨语言边界。 | `TRAIN-DATA` Ch27 |
| [2304.08467](https://arxiv.org/abs/2304.08467v1) Gist | 依赖重复输入时，可训练受限 attention mask 让少量 gist token 代替原提示；需核 warm/cold、KV/FLOPs/壁钟和复制文本失败，不等 lossless prefix cache。 | `AGENT-CONTEXT` Ch75 |
| [2304.08480](https://arxiv.org/abs/2304.08480v1) DisCo-CLIP | 完全复制全局对比 loss 产生每卡二次矩阵；分解本地与远端梯度并通信聚合，核梯度数学等价、显存分母与通信负担。 | `TRAIN-DISTRIBUTED-TRAINING` Ch36 |

代表性排除：[2304.07862](https://arxiv.org/abs/2304.07862)全摘要仅以现成 T5/prompt 投射新闻推荐特定任务，未展示可转移的系统选择或反证；[2304.08354](https://arxiv.org/abs/2304.08354)工具框架主要为综述，但有 17 工具实验，不能按“综述”直接排除，先核对是否真正提出新型错误定位或只列示例。普通代码修复 [2304.07840](https://arxiv.org/abs/2304.07840)可定点核预训练与架构的公平消融；不是安全利用研究。另待定点：MasaCtrl、MiniPile、Sabiá、MLRegTest、VALOR、文本时空稀疏、3D/音视频及系统新机制；具名重要修订要核 InternImage、LUT-GEMM、Semantic Uncertainty 与 GLIGEN 是否实际新增可采用证据，不能按标题重计。触发限制主题的条目不继续打开。

## 正文与早制品

- 上述 11 项已分别直接读 exact v1 HTML 的关键机制、对照和反侧；落在 [作者日报](../../19/README.md#4-证据与知识整合)，尚未得到独立准入或整日回执。OpenAssistant 制品 [作者公告](https://projects.laion.ai/Open-Assistant/blog/2023/04/15/open-assistant-released)在早窗已开，早期[制品卡确版](https://huggingface.co/datasets/OpenAssistant/oasst1/blob/56e16363c12104182b8ad8173591b4d1e31c1faa/README.md)明确把采集截止与待发表的论文分开；本日论文只审新增流程、抽样和评价。API-Bank 限安全范围内普通工具；未读安全相关利用做法。

## 次批实际核验停点

- 机构原件补过：OpenAI [Research 15:15:25Z](https://web.archive.org/web/20230418151525id_/https://openai.com/research)与 Meta [Publications 06:12:19Z](https://web.archive.org/web/20230418061219id_/https://research.facebook.com/publications/)均为 HTTP 200、对应 `Memento-Datetime`，保留[前者](20230418151525.openai-research.html.gz)和[后者](20230418061219.meta-publications.html.gz)。OpenAI Research Papers 首条时间 03-17；Meta 可见列表标 06-18～08-06 并有 Load More，不能证明当日收全或把未来 label 当当天首公开。另以精确 CDX 重跑 11 固定键，OpenAI 一捕获、其余 10 返回 200 空（含文心中文、MiniMax 英文）；ChatGLM 与 ERNIE 提交 API 都 403，不算阴性。Seed [现行年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四个 locale/type 切片 11/0/0/0、无续页，北京 02-20 与 05-25 间无返回日期。仅限这些入口。
- **重要修订拟准入：[LUT-GEMM v2](https://arxiv.org/html/2206.09557v2) → [v3](https://arxiv.org/html/2206.09557v3)**（Replace #645）。单卡量化生成路线旧版已有；v3 新增与 OPTQ 的显式反量化/再 GEMM 对照及分组/质量 trade-off。v3 Tables 2、5–6：OPT-175B 同一第一 FFN 的 A100 80GB FP16 激活，INT3 OPTQ 0.3599ms、LUT 合成执行 0.1956ms；全模型单卡 106.5→51.6ms/token，八卡 FP16 42.4ms/token 非同资源，且 PPL 若干行取自 OPTQ。候选限定为确版新增对照，不重记旧机制或声称更低比特普遍更快。
- **重要修订拟准入：[GLIGEN v1](https://arxiv.org/html/2301.07093v1) → [v2](https://arxiv.org/html/2301.07093v2)**（Replace #752）。旧版已具边框和 keypoint 控制；新 §5.3、Appendix A 增密集空间对齐条件及独立的 U-Net 输入交接，与局部 token 分责。新增深度/边缘/法线/语义附图是可用性证据，不是公平同预算质量表或严格约束。Table 6 旧版已有，不当新增；可新记的是条件接口，不是主模型或控制阈值。
- **不重计：[InternImage v3](https://arxiv.org/html/2211.05778v3) → [v4](https://arxiv.org/html/2211.05778v4)**（Replace #713）。电子正文、表、图题的可见差集中在聚合组权重的数学符号和解释，未见新对照。Semantic Uncertainty 尚须按确切 ID 对榜（不能按模糊题名）。
- **次批拟增加**：[#180 MLRegTest v1](https://arxiv.org/html/2304.07687v1) 有三维对照（序列长度、采样敌对性、形式语言族），Table 10 平均 SR/LR/SA/LA 0.900/0.862/0.679/0.659，不能据代理预测自然语言；[#250 Sabiá v1](https://arxiv.org/html/2304.07880v1) Table 1 分原生/译制葡语，LLaMA-7B 20.2/45.8 对继续预训 43.4/53.6，不隔离领域知识、语种与额外训练费；[#452 VALOR v1](https://arxiv.org/html/2304.08345v1) Table VIII 多模态组增配有下游增降，不把所有配对作为免费全优，仅文本对照，不处理音频制品；[#480 MiniPile v1](https://arxiv.org/html/2304.08442v1) Tables 2–4 6GB 与较大预训 checkpoint 的共同微调协议（BERT CoLA 56.5→45.0，GLUE 平均 80.9→79.0），无等预训预算或随机切片归因；[#490 MasaCtrl v1](https://arxiv.org/html/2304.08465v1) Fig. 12 和 §§4、6 中过早读源自注意力会压过目标布局，过迟退回无保真条件，未观察到跨像素或生成任意细节的通用保证。五项已读全摘要与列出的实际主证据，待写入日报和逐项 Books owner 结论。

## 当前移交

- 更新：上列五首版和两修订已写入 [日报 §3/§4](../../19/README.md#3-候选与判断)，另对 [STAS v1](https://arxiv.org/html/2304.07520v1)两代理合作玩具和[宽基线双视图 v1](https://arxiv.org/html/2304.08463v1)极线采样/实际消融完成审阅并纳入。当窗公告 ID `2302.09664` 未出现，不能把该已知 Semantic Uncertainty 线索作为本窗 Replace。视角人脸/追踪适用性等受限、窄任务条目不据题名扩大后续审阅。见 [作者交接](AUTHOR_READY.md)。
- 代表性临界排除：[2304.08354 v1](https://arxiv.org/html/2304.08354v1#S4)普通实验 Table 2 跨工具比较有无示例和训练方式，但没有在同工具同任务下隔离参数、执行回执和多步失败原因；不另计宽研究框架，保已有受控 API-Bank 证据。[2304.07840 v1](https://arxiv.org/html/2304.07840v1#S5.SS1)有同架构对照预训练初始化及有无评审文本，但局限 Java 与英文、同语料非等预训练预算、以文本匹配计修复；不复写为可执行正确或安全结论。不给安全用途任何证据。阿里云通义作者新闻稿明标北京 04-11，排除这条具名早发；不据此断定 04-18 无该机构发布。
