# 2023-03-17 Daily：本窗原件与首轮发现

唯一来源窗为北京时间 2023-03-16，UTC `[2023-03-15 16:00, 2023-03-16 16:00)`。2026-12-26 +08:00 本日独立启动，原件暂存在 `/tmp/asd-march17-writer/`。[首批独立准入](ADMISSION_COORDINATOR.md)已通过八个 arXiv 首版和一个具名发布，不代日级复核。Hunyuan 依指令暂停、未访问；不使用 Catchup 或 Weekly。

## 原榜与边界

- [CS 中段 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230316000000&to=20230316155959&output=json&filter=statuscode:200&fl=timestamp,length&limit=15)首 15 条用于定点回放。[00:26:48Z](https://web.archive.org/web/20230316002648id_/https://arxiv.org/list/cs/new)三段仍是 Wed, 15 Mar；[00:30:14Z](https://web.archive.org/web/20230316003014id_/https://arxiv.org/list/cs/new)、[00:56:51Z](https://web.archive.org/web/20230316005651id_/https://arxiv.org/list/cs/new)、[右界后 16:02:54Z](https://web.archive.org/web/20230316160254id_/https://arxiv.org/list/cs/new)三段均实际标 Thu, 16 Mar，右界抓取不增加新公告日期。在本窗 New 264 条（#1–264）、Cross 51 条（#265–315）、Replace 222 条（#316–537），537 个唯一 ID。
- 对原榜只查 LLM/PTQ、稀疏/低秩、主动感知/基础模型适配、生成分解、推理成本、RAG/系统资源等约定主题及近义标题；定点读完整相关摘要、项目原版、修订信号。宽榜不转成 537 条队列。
- [DataCite arxiv.content/registered](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-15T16%3A00%3A00Z+TO+2023-03-16T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)沿服务 `links.next` 实取 300/300/79，三页 total 679、679 个唯一 DOI，末页无 next。登记只补身份 / v1 时间线索，不反推修订或来源覆盖。

## 初拟候选（可校准命题）

| 原始材料 | 约束 → 具体增量 → 要重新考虑的选择 |
| --- | --- |
| New #39 [R²: Range Regularization v1](https://arxiv.org/abs/2303.08253v1) | 极值会扩大低比特范围和步长；在全精度训练中直接用极值/软极值项塑造范围；是否可在能重新训练时先塑形再量化，而不是等部署时选择裁剪。原样本包括 MobileNetV1，不推到 LLM；`INFER-GPU-MEMORY` / `TRAIN-PRETRAINING` 交界。 |
| New #47 [Chat with the Environment v1](https://arxiv.org/abs/2303.08268v1) | 被动观测不足以判别部分环境状态；让语言规划器调用为获得信息而执行的动作再更新多模态观察；比较为获取状态和直接执行任务的闭环，须核实际技能/实验，不当成端到端安全 VLA；`MULTIMODAL-EMBODIED-VLA`。 |
| New #61 [A Comprehensive Study on PTQ for LLMs v1](https://arxiv.org/abs/2303.08302v1) | 权重名义位数隐去分组元数据；作者在近似有效位数对照中比较高位粗分组与更低位细分组，并跨模型比较 RTN 与 PTQ；选择不能只看 4-bit 标签，不先声称硬件加速；`INFER-GPU-MEMORY`。 |
| New #70 [VideoFusion v1](https://arxiv.org/abs/2303.08320v1) | 帧独立噪声不显式建模内容共享；每帧共享基噪声加逐帧残差，由两学习分支预测，还涉及图像预训练复用；判断何时从超参数调优转向显式相关噪声，分开质量、时序和训练先验；`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| New #168 [Large Language Model Is Not a Good Few-shot Information Extractor, but a Good Reranker for Hard Samples! v1](https://arxiv.org/abs/2303.08559v1) | 直接让 LLM 全量抽取成本高且不一定准确；小模型判难样本，用 LLM 重排候选；核 8 数据集/3 任务的成本和候选召回上限，判断是否适用路由而非替换全链；`INFER-SCHEDULING` 的性能边界 / `AGENT-RAG` 的重排类比不冒充本文检索任务。 |
| New #231 [ResDiff v1](https://arxiv.org/abs/2303.08714v1) | 各频率分量都靠扩散会重复求简单结构；CNN 给低频条件，扩散拟合输入特定残差，有频域引导；核等计算对照与条件误差，限定 SISR；`MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| Cross #278 [Sharing Low Rank Conformer Weights v1](https://arxiv.org/abs/2303.08343v1) | 端上权重容量不等于可调用层数；按整块、子模块和低秩因子不同粒度重用，在消融中区分实际参数与虚层深度；核 WER、模型容量但不把虚深度当省 FLOPs；`MODEL-TRANSFORMER-LAYER` 的共享权重邻接。 |
| Cross #301 [Speech Signal Improvement Using Causal Generative Diffusion Models v1](https://arxiv.org/abs/2303.08674v1) | 仅网络卷积因果，整段归一化仍会使用未来信息；同时替换全局归一化为随因果前缀更新的增益控制；核因果性与实际按时完成的区别，原件明确非实时赛道；`MULTIMODAL-GENERATIVE-PARADIGMS`。只读一般语音处理，不取生成音频。 |
| 表外 [Introducing Microsoft 365 Copilot](https://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/) | 单向提示不能代表跨应用企业系统；作者公开描述 Graph 与应用数据对 LLM 请求前后接地并宣称继承权限边界；可能改变编排/授权需要放在哪一层。官方页 `article:published_time=2023-03-16T15:00:04+00:00`，BJT 23:00:04；预览阶段，不能证明实际隔离、实现细节或效果；`AGENT-PLATFORM`。 |

## 排除分层、修订与恢复

- **应用 / 资源而非机制：** New #22 的图生成具体用于房屋布局、#76 DiffBEV 的条件去噪只支持特定驾驶感知任务，摘要未给基础生成/闭环的可比较增量；Cross #276 新增多感测语音资料而非可复用机制。New #118 的非均匀通信量化面向单跳去中心联邦拓扑，原摘要没有连接本项目集中式大模型通信压力的证据。New #257 的云托管跨机器工作流是 AI 引导的仿真实验，非本项目大模型生命周期验证。医学、专门无线感测、音乐、武器化、密码与攻击主题仅安全分流，不展开原文或附件。
- **主题有关但未形成研究对照：** New #249 [Socratic prompting](https://arxiv.org/abs/2303.08769v1)完整摘要以哲学问法的模板分类及示例为主，无明确对照或可归因的 LLM 推理机制。SRC-BAIDU-ERNIE 的 [Baidu Inc. 当时原始新闻稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-bot-the-latest-generative-ai-mastering-chinese-language-and-multi-modal-generation-301774240.html) `datePublished=2023-03-16T14:20:00Z` 对应 BJT 22:20；正文有发布/演示与厂商能力表述，无当日可验的新训练、模型契约或部署机制，首筛不入选；公司 IR 直链 403，新闻稿不替代历史技术目录。若找到当天官方技术正文，以具体机制/对照重开。
- **同家族及明确纠错：** New #251 GPT-4 arXiv v1 在 16 Mar 榜，但作者已有 BJT 03-15 的同名历史首发技术 PDF；以该前一事件的安全技术段为定点比对对象，不当二次首发，不浏览攻击或生物方法。Replace #532 是 [ODE-style Generative Diffusion 确版 v2](https://arxiv.org/abs/2303.08063v2)作者撤回，官方记录 v2 提交于 2023-03-15 15:48:41Z，实际榜限定公开日。现行 v4 是 2026 年的另一撤回版本，不是本窗的确版。仅保留撤回身份，不采用家族的正面命题或 Books。

## Replace 确版作者比较

| 序号与父版 | 供非作者裁定的差额及拟处置 |
| --- | --- |
| #375 [DreamBooth v2](https://arxiv.org/html/2208.12242v2#S4.T3) / [v1](https://arxiv.org/html/2208.12242v1) | **拟收实证差额。** v1 已有 prior-preservation loss。v2 增 [§4.3 Table 3](https://arxiv.org/html/2208.12242v2#S4.T3) 同 Imagen、15 个主体的含/不含损失定量权衡，PRES 0.664→0.493、DIV 0.371→0.391，subject DINO 0.712→0.684；类别多样性收益不能当个体保真。限定作者代理与个性化，不取媒体，不重报原机制或用录用作依据。 |
| #394 [MAPL v2](https://arxiv.org/html/2210.07179v2#S4.T5) / [v1](https://arxiv.org/html/2210.07179v1#A1.T5) | **拟收可比条件的反侧。** 新正文 Table 5 用同 CC-clean、单种子、CLIP-ViT-L/14 和 Transformer mapper，换 GPT-J→OPT-6.7B：0-shot VQAv2 33.54→23.26，OK-VQA 13.84→15.27；底座更换影响不同任务，不由参数跨模型单因素归因。映射结构本身不是本次首发；旧附录消融无此 GPT-J/OPT 同图像骨干对照。 |
| #468 [Evaluating LLMs in Theory of Mind v3 PDF](https://arxiv.org/pdf/2302.02083v3#page=9) / [v2 PDF](https://arxiv.org/pdf/2302.02083v2#page=10) | **收受控任务新增切片，不采人类能力类比。** v3 pp. 9–10/Fig. 3 实际补 GPT-4，两类各 20 题组，报告新模型 100%（transfer）、90%（contents），同 v3 的 text-davinci-003 为 95%、85%。v2 对同旧模型却报 100%、85%，未说明变化来自更数据、重跑或勘误，仅用 v3 内部比较。此 ID 不同于 03-16 的 #528 `2302.08399` 空格纠错。HTML v2/v3 均 404，实取两版 PDF 200。 |
| #528 [3D-aware Text-to-3D v2](https://arxiv.org/html/2303.07937v2#S5.SS2.SSS0.Px2.p2.1) / [v1](https://arxiv.org/html/2303.07937v1#S5.SS2.SSS0.Px2.p2.1) | **收协议纠错。** §5.2 的 COLMAP 代理把 100 个固定半径相机姿态从“相同 azimuth”更正为“相同 elevation”，影响视角评价的采样方向。26 个表行和 15 个图注确版相同，不证实新实测或更换模型、数据。v3 提交晚于实际回放，不回填。 |
| #440 [Policy Adaptation v3](https://arxiv.org/html/2212.07398v3) / [v2](https://arxiv.org/html/2212.07398v2) | **拟排。** 有正文澄清而不只元数据：两套实验的标签模型输入/训练描述补充、术语及引文改动；27 个结构行中实测数字未变，原场景反馈分责未变，无另行对照；不展开实际动作。 |
| #471 [Unpaired Data v3](https://arxiv.org/html/2302.06232v3) / [v2](https://arxiv.org/html/2302.06232v2) | **拟排。** 同序解析 271 个段、249 个表行及 8 个图注一致；没有观察到改变理论条件或实证的差额。 |
| #474 [Workflow Interface v2](https://arxiv.org/html/2302.07652v2) / [v1](https://arxiv.org/html/2302.07652v1) | **拟排。** 新描述含给原型接 Nextflow 的插件；57 个表行、12 个图注一致，插件不等协议新能力，也未新增基础模型调度控制/成本证据。 |
| #529 [Sparse Latent Point Diffusion v2](https://arxiv.org/html/2303.07938v2) / [v1](https://arxiv.org/html/2303.07938v1) | **拟排。** 补 SLIDE 名称与引文、明确对照潜点数量及附录交叉位置；8 个表行不变，无新对照或相反结论。既有 2,048 点评价协议在 v1 可读；只澄清，不把它当新实验。 |

[Laplace 非作者确版准入](REPLACE_INDEPENDENT.md)确认四入四排，及 #532 的本窗精确 v2 撤回。受影响差额按该回执进入正文，不把本回执当作日级通过。

## 每日机构原入口与停止点

- [OpenAI Research 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200)唯一 [02:49:34Z 实际首屏](https://web.archive.org/web/20230316024934id_/https://openai.com/research)短时 Archive 503 后重试 200，20 项日期从 GPT-4 的页面日期 03-14 跳到 01-11 至 2022-01-24；不把这个展示标签当作本窗首发。官方 RSS 1,492 个条目按 pubDate 裁窗 0。GPT-4 已有在先原官方技术披露，arXiv #251 不重发。未证明首屏以后题录变化，恢复须同窗原目录或具名、确日技术资产。
- [Anthropic Research 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200)单一 [03:23:18Z 首屏](https://web.archive.org/web/20230316032318id_/https://www.anthropic.com/research)，直接回放恢复 200；14 个主列表日期首为 02-15，向前到 2021-12-01，另见 2022-04-12 专题；已跳旧不追历史页。单一原件不覆盖整窗变化。
- Google [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-15T16%3A00%3A00Z&published-max=2023-03-16T16%3A00%3A00Z&max-results=50) HTTP 200、totalResults 0、无 entry/next；[Pubs 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200)及 [旧 DeepMind CDX](https://web.archive.org/cdx/search/cdx?url=www.deepmind.com%2Fblog&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200)均 200、空。两入口 Availability 分别只指到 03-15 05:48:59Z 和 02:23:11Z，均早于窗左界；Google Blog 不代 Pubs/DeepMind，恢复需可读同期入口或具名的定日技术稿。
- Meta 现代 [FAIR 14:48:14Z 同期首屏](https://web.archive.org/web/20230316144814id_/https://ai.facebook.com/research/)实际 200；四个有显示日期的出版条目是 03-08、02-23、02-21、02-20，重复展示只计一次。专题链接不充这一天的题录。[旧 FAIR 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2Fpublications%2F&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200)空；[Newsroom 原窗口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-15T16:00:00&before=2023-03-16T15:59:59&per_page=100&_fields=link,date_gmt,title)实际空，不能用作 FAIR 补齐。待同期可读研究目录、分页或具名原件。
- [DeepSeek www 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=www.deepseek.com%2F&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200) 200 空、Availability 服务内超时，另核 [2022 根域回放](https://web.archive.org/web/20230201222427id_/http://deepseek.com/) 200 只是 JS/cookie 中间页；不依 GitHub 组织成立时间关闭网站。[智谱 Research 精确窗](https://web.archive.org/cdx/search/cdx?url=www.zhipuai.cn%2Fzh%2Fresearch&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200) 200 空，[先前具名 ChatGLM 同仓](https://web.archive.org/web/20230314092105id_/https://github.com/THUDM/ChatGLM-6B)只用于去重，不代表 Research 历史无其他产出。
- Seed [论文/博客回填接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类 article_type 1–4 各 200、total 为 0、has_more=false；只约束现行入口。[ERNIE Blog](https://web.archive.org/cdx/search/cdx?url=ernie.baidu.com%2Fblog%2Fzh%2F&matchType=exact&from=20230315160000&to=20230316155959&output=json&filter=statuscode%3A200) 200 空，[同窗原仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-15T16%3A00%3A00Z&until=2023-03-16T15%3A59%3A59Z&per_page=100)本次 200 空数组。具名同窗新闻稿作为产品事实，不作为技术结论；须同期技术原发才重开。MiniMax [英文](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20230316080000)、[中文](https://archive.org/wayback/available?url=www.minimaxi.com%2Fblog&timestamp=20230316080000)及 [Agent](https://archive.org/wayback/available?url=agent.minimax.io%2Fdocs%2Ftechblog&timestamp=20230316080000)近邻实际为 2026-06-01、06-03、07-27，不当同窗资料。
