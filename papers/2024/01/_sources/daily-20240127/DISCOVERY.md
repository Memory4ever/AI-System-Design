# 2024-01-27 Daily：发现与首批准入校准

本日来源窗为北京时间 2024-01-26（UTC 01-25 16:00 至 01-26 16:00，右开）。不复用前日报候选清单。

## arXiv 公告原件

- 共享 CDX 只定位快照：选 [20240126050233 回放](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new)，原 URL `https://arxiv.org/list/cs/new`，CDX digest `JDW4W23Y52T3UVUXI6CV3ZROU66FXPPO`。读取 HTTP 200，解压 HTML 1,076,981 bytes，SHA-256 `3a1a6542377f3d0b3cfc582b60f7a487b91dbe61503f66ed74de1bfbf10db762`。
- 正文 dateline 为 01-24～01-25 收稿、`announced Fri, 26 Jan 24`；New/Cross/Replacement 三个 h3 都为 `Fri, 26 Jan 24`。页面声明 1–555，HTML::TreeBuilder 解析 555 对 dt/dd，New #1–297、Cross #298–335、Replacement #336–555。按[当期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，常规 Thursday 20:00 EST 对应 Friday 09:00 BJT，本窗无清单延期。公告日由 dateline 支持，不把名义时刻或抓档时刻贴给论文。
- 从注册表的核心及补检 12 类，按语言/基础模型、模态/生成、训练交通量、GPU/量化/部署、检索/Agent 三段切片。对标题及页内摘要初次主题选择用 `language model / llm / foundation model / prompting / multimodal / mixture of experts / world model / vision-language / fine-tuning / GPU / Transformer / text-to-image / diffusion model / tensor parallel / retrieval augmentation / speculative decoding / quantization / collective communication`；处理到 #555 共 114 个位置命中。主题词并非准入或最终覆盖；保留标题补检、相关完整摘要和版本判断，未把 555 个位置变成逐项审阅队列。

## 首批与代表排除

| 位置和精确题摘 | 本轮初判 | 理由和恢复边界 |
| --- | --- | --- |
| #92 [LocMoE v1](https://arxiv.org/abs/2401.13920v1) | 拟入，Ch21 | 专家分配不能仅看负载：引入分层本地性与容量界以减少跨节点 All-to-All，改变路由器选择。核 Ascend/PanGu-Sigma 对照及容量界实际前提。 |
| #142 [RaLMSpec v1](https://arxiv.org/abs/2401.14021v1) | 拟入，Ch76 | 迭代检索的串行关键路径不是单纯生成；预测检索并按原语义验证，有条件把延迟换成额外工作。核精确/近似检索的语义及反例。 |
| #183 [FP6-LLM v1](https://arxiv.org/abs/2401.14112v1) | 拟入，Ch49 | 六位压缩率不足以保证低延迟；作者用权重布局、融合解包/升精度与已有 Tensor Core 打通执行路径，需分核 footprint、kernel 与归一化端到端。 |
| #273 [ServerlessLLM v1](https://arxiv.org/abs/2401.14351v1) | 拟入，Ch56 / Ch59 | checkpoint 驻留决定冷启动下界；联合格式、多级读取、可迁移请求和本地性调度可能改变 placement。核迁移状态与真实并发条件，不把后版扩展并入 v1。 |
| #215 [DeepSeek-Coder v1](https://arxiv.org/abs/2401.14196v1) | 真正 arXiv v1 归属本窗；拟入/早公开待拆 | 作者论文研究项目级语料与填空训练，可能改变 repo 内上下文构造。和[作者仓库](https://github.com/deepseek-ai/DeepSeek-Coder)早期模型发布是不同事件，先核新增正文，不搬皮已披露事实。 |
| #153 [Goal-oriented Prompting Survey v1](https://arxiv.org/abs/2401.14043v1) | 代表排除，读完整摘要 | 既有工作归纳为五阶段、给使用场景，不见作者新增独立的评价控制或足以修正判断的本文证据；不把“有 taxonomy”本身当作机制。 |
| #72、#94 | 标题范围排除 | 分子领域生成/理解，与项目主线无关；按 AI for Science 暂缓及安全边界，不处理可双用细节。 |
| #70、#489 等安全相关位置 | 保留复核信号 | 仅检查范围、版本、撤回/纠错及可合法采用的防御聚合结论；不处理攻击或漏洞利用方法。 |

## 机构与触发线索

- SRC-GOOGLE-AI：[Google Research 1 月档](https://research.google/blog/2024/01/)有 [Mixed-input matrix multiplication](https://research.google/blog/mixed-input-matrix-multiplication-performance-optimizations/) 01-26，邻接 01-23 与 01-31。博客公开在线类型转换与 warp fragment 规整替代离线重排的取舍，拟指 Ch49；先核 CUTLASS 更早 artifact、原日期时区和论文 FP6 的机制身份，不能把两者变成同一事件，也不把 A100 microbench 当整模 serving。
- SRC-GOOGLE-AI：[DeepMind Learning Universal Predictors](https://deepmind.google/research/publications/42394/)日期标 Jan 26，原站说明 venue 为 arXiv。拟核原始论文公告或更早稿与此目录日期的关系；不据研究目录日期抢归属。
- SRC-TENCENT-HUNYUAN：用户暂停，未检搜索引或归档。
- 其余每日来源尚未锁定处置；按需仅打开确有日期、项目或正文需要的入口。

## 续跑核验

- 本地共享 `20240126-20240126050233.html` 再读：公告 dateline、New/Cross/Replacement 标题均为 01-26，首尾 1–555；原记录 #92/#142/#183/#215/#273 的 ID 和位置一致。仅对另一日原榜定点查 #235（不重筛该日）。
- Google Blog 的相同主线在 [CUTLASS #1084](https://github.com/NVIDIA/cutlass/pull/1084) 已公开：`created_at=2023-09-11T06:33:31Z`、`merged_at=2023-09-27T15:18:31Z`，对应 [merge SHA](https://github.com/NVIDIA/cutlass/commit/7d8317a63e0a978a8dbb3c1fb7af4dbe4f286616)。PR 已公开 canonical TN、共享内存宽读、warp 寄存器布局调整、packed 数值转换及 A100 microbench。01-26 博客的 A100 40GB 矩阵形状 3456×4096×2048 不等于 PR 复现命令的 K=8192，但也没有提供支持新选择的匹配离线重排/整模对照；排除为既有机制的说明，不把局部算子与 FP6-LLM 论文合并。
- Learning Universal Predictors：在 [20240129020355](https://web.archive.org/web/20240129020355id_/https://arxiv.org/list/cs/new#item235) 原页 New 段 #235 核得 2401.14953，三段标题均 Mon 29 Jan、首尾 1–471/471；不是 01-26 榜。DeepMind 目录的 Jan 26 与提交日相同，未取得当时已公开正文的原件，不能替代 arXiv 公告事实。
- DeepSeek-Coder：读[固定 README](https://github.com/deepseek-ai/DeepSeek-Coder/blob/b71adabb8cbeeded9aa77450bbedfc56e45087a6/README.md)，提交字段 2023-11-29T05:22:36Z，已明确 2T/project-level/16K/fill-in-the-blank；不把披露过的特性重算。v1 §§2.2–2.3 将依赖相邻性保留到样本及去重单元，§4.3 Table 7 基线统一 BM25 跨文件上下文（512 tokens）、序列上限 2048、输出 50。6.7B 同样有 retrieval 的 Java exact match 17.72% vs 16.64%、C# 16.23% vs 14.48%；Python exact match 接近（16.14% vs 16.02%），相应 edit similarity 略退（66.51% vs 66.65%）。不要把局部改善当通用项目理解或 FIM 独立因果。[11 月发现线索](https://www.youtube.com/watch?v=jwX9Tn1FjAk)描述栏自称有早期技术报告链接，非日期/身份原件；早期作者项目仓库 API 404。定点查这条早稿究竟是否已含本差额，不要求否证所有发布渠道。
- 机构补检先按来源组查 `January 26, 2024` / `2024-01-26` / `1月26日` 配 `research model training inference publication` / `大模型 论文 公开`，日期范围 01-24 至 01-29 仅用作发现，逐查询首屏。百度[当日三星合作公告](https://cloud.baidu.com/news/news_f4814915-a9c0-43e3-a58a-6023a200b994)是既有服务接入、功能与商务消息，不披露改变部署、训练或模型约束的新机制，排除；不填满 ERNIE 技术覆盖。OpenAI 社区讨论不作机构论文。按需 OpenReview 出现 [Dynamic sparse no training](https://ora.ox.ac.uk/objects/uuid%3A51844b2a-d697-4e22-85b7-c1af334f87ea) 的 publisher date 线索，须取 OpenReview 公开日期、正文与首次公开关系；不能因为搜索返回今天就判当窗或未触发。

## 续跑标题补检

按发现清单 12 类，以既有术语加 attention/agent/compression/accelerat/alignment/reasoning 等对标题查漏，扫至 #555；取相关 New/Cross 的完整原题摘复判，不先把无摘要的 Replacement 标题当成贡献。首批 4 项的原文反侧与章节检查已进入报告 §4，未获非作者校准。下列为代表处置与具体恢复点：

- 读题摘排除 #8（缺模态补虚拟输入仅证情感分类，未给基础模型缺失/不确定性机制验证）、#84（多客户端缺模态原型面向通用联邦任务，未连接主线训练执行）、#229（关键短语提取拼接既有 code LLM，未给机制可控或多语独立反证）、#238（神经波是 Transformer 类比，没有可移植的模型机制或评价）、#252（对已有推理拓扑做术语和方案归纳）、#281（在土耳其语上使用已有 UL2，没有证明改变架构或训练数据选择的边界）。
- New/Cross 增量待评估重点：#59（使用者置信度区别于模型内部置信度）、#66（把教师从部署移至提示制备）、#91（对真实网页操作与多模态判分分开校验）、#107/#121（适配与个性化生成）、#130/#140（跨任务流程复用与不确定性门控）、#141（数据和评测组合契约）、#180（张量分解与恢复）、#205/#246（少样本选择与变换后的 tokenizer 成本）、#296/#297（扩散表示组件消融、非配对模态的结构迁移）、#309（带温度门控在 Gaussian MoE 的可辨识性理论）。继续对照真实贡献、日期与早公开后，按评分逐项处理；这些不是已经封闭的清单。
- Replacement 定点取准入相关版本差额，优先 #384/402/432/478/493/495/500/509/525/533/539/540/546。只有实质新增且影响项目判断才继续，不重复评分旧 v1；安全信号仅处理撤回/纠错和可采用的聚合防御边界，交独立复核，不展开方法。

## 机构定点补核

- OpenAI [RSS](https://openai.com/news/rss.xml)按 XML item 读完 1,441 项，`pubDate` 转北京时间。01-25～27 唯一条目为 01-25 08:00 GMT 的 embedding/API 公告，非 01-26；不把论坛或邻日的记录平移。
- Anthropic [Research 邻近回放](https://web.archive.org/web/20240128223818/https://www.anthropic.com/research)的实际正文可读，104,171 bytes，本次最近标注为 Jan 14。按 01-26 官方域主题补检首屏无直接原件；限所见 Research 日期目录。Qwen [归档](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)原响应需 gzip 解压，正文最近索引日期为 01-25 和 01-23，无本日发布入口。
- Meta [Research 归档](https://web.archive.org/web/20240129125156/https://ai.meta.com/research/)读到精选/领域而非按日可穷尽目录；Kimi [近窗回放](https://web.archive.org/web/20240129143743/https://kimi.moonshot.cn/)只返回 6,745 bytes 的前端壳。不能以两者担保零结果；只在取得同期历史目录或可归窗的作者原件时局部重开。MiMo 核[公司报告 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)限定第一款为 2025-04。
- DeepSeek 作者项目的[提交 Atom](https://github.com/deepseekcoder/deepseekcoder.github.io/commits/main.atom)将 [2023-11-10 固定页面](https://github.com/deepseekcoder/deepseekcoder.github.io/blob/c570a714b394555551d5c7c7fcef9e4e4043b8da/index.html#L305)与 [2024-02-01 的新增链接差分](https://github.com/deepseekcoder/deepseekcoder.github.io/commit/c3df838aa54f159d470f53eaf7d481c5d143bc05.patch)直接相连：早页标明报告尚未公开，后提交首次在此页加 `2401.14196.pdf` 链接并删除待发布文案。现页不是 2023 年早稿证据；此前日期切片 API 403 的具体障碍已由 Atom 加固定页面消除，不作全网最早性断言。
- 纠正上文拟入范围：2023-11 的[作者固定 README 的 Data Creation 段](https://github.com/deepseek-ai/DeepSeek-Coder/blob/b71adabb8cbeeded9aa77450bbedfc56e45087a6/README.md#data-creation)明确已有依赖关系排序、拼接互依赖文件为样本、仓库级 MinHash；[作者仓库 issue #3](https://github.com/deepseek-ai/DeepSeek-Coder/issues/3)还公开保留 11-04 贡献者回复，说明采用 StarCoder 式评测去污染，但不能以此证明无污染。论文 §4.3 Table 7 的具体新增是 6.7B 在同一 BM25 检索条件下对仓库级与文件级语料做对照：Java 和 C# 的 exact match 改善，Python 的 edit similarity 略退；没有独立分离依赖排序、去重、语料组成或训练预算的贡献。更早可定版的同控制表格才会重开首公开；目前可送独立准入校准，不用早期 README 作为 Table 7 的数据出处。
- 智谱[官方纪要](https://www.zhipuai.cn/zh/news/8)正文确认 2024-01-16 技术开放日，页面元数据标记 2024-04-21，不能当活动时间。01-26 的官方域查询未给出可归窗新技术载体；只有取得 Research/GLM 的同期日期切片或 01-26 原件才重开该行。
- 百度千帆：[PyPI 0.2.9 JSON](https://pypi.org/pypi/qianfan/0.2.9/json)显示 wheel 上传 `2024-01-25T16:36:16.288068Z`（北京 01-26 00:36），[0.2.9rc0](https://pypi.org/pypi/qianfan/0.2.9rc0/json)首包 `2024-01-23T15:57:05.770860Z`。按 [rc0 → 正式版的固定 SHA 差分](https://github.com/baidubce/bce-qianfan-sdk/compare/4c020baff4df2513d73ef8dbda7d8d84dafe6d8e...ec90d2aa0862b5511638d1e5005f673a2098a878.patch)查看 10 笔：客户端可接 BOS、Semantic Kernel 新连接器，另有训练配置校验及本地预处理；[固定算子文档](https://github.com/baidubce/bce-qianfan-sdk/blob/ec90d2aa0862b5511638d1e5005f673a2098a878/docs/local_data_clean.md)说明是已有文本过滤启发式的客户端封装，未给新的训练采样、调度、评价语义或可比较结果。排除该 SDK 事件，不推断同期 ERNIE 研究覆盖；以同期技术列表或当窗作者技术原件定点重开。
- DSnoT 只针对 Oxford 线索核身份：ICLR 正式条目与 [2310.08915v1](https://arxiv.org/abs/2310.08915v1)已披露同一不重训、修正稀疏权重掩码的核心机制；arXiv 版本史在 2023-10-17 至 2024-02-26 之间无修订，01-26 机构日期没有一手新增机制依据。不把同机制作为当窗首发，也不扩扫会议。

当前停点：首批四项已作精确版本和 Books 现文比较；待独立校准、Ch56/76 PRE 与写入协调。继续 [标题补检](#续跑标题补检) 的具体筛选、剩余机构源与实际触发，不重读四项通篇。

## 追加精确版本停点

- [#500 APP](https://arxiv.org/html/2312.11819v2) 的 01-26 Replacement 处置完毕：原 v1 的 §V-C 与自动搜索论证在 v2 被删，v2 §IV/V 只按公布的配置验布局和执行引擎，见报告。这里不审 v3。
- [#533 BiTA v2](https://arxiv.org/html/2401.12522v2) 的作者审阅完成：App. B 保留 v1 §3.2 树构造，只把展开与核验过程写实；App. C Tables 7–8 补任务分布与提示消融，Table 9 补对话及代码上的树宽反例，成为本次修订的新增控制。见报告 §4，不移 v1 日期。
- [#402 DLM early exit v3](https://arxiv.org/html/2305.10818v3) 和 [#493 Fine-Tuning or Retrieval v2](https://arxiv.org/html/2312.05934v2) 已读精确版正文差分，见报告 §4：前者有反向熵阈值纠正，后者加史前史对照并调整旧行，不能按普通格式变动排除。
- #540 TempRALM 的 [v1](https://arxiv.org/html/2401.13222v1) 与 [v2](https://arxiv.org/html/2401.13222v2) 提取 `article` 的段落、图题、表行及公式替代文本，归一化空白后 101 段逐项相同；公式与结论文本不变，未见影响当窗判断的修订。未作图文件字节同一性声明。
- [#539 Visibility into AI Agents v2](https://arxiv.org/html/2401.13138v2) 与[上一精确版](https://arxiv.org/html/2401.13138v1)按同一办法对照：154 段相同，无新增可采督导机制或评价。#495、#525、#546 的当窗版本分别只剩 1、2、1 个正文段落差异（待核字句），不能凭段落数判重要性；#384 的压缩口径和图表、#478 的体系变化及 #509 的安全评估结论还需对照实质差额。
- 其余具名 Replacement 的当窗版已定位（供逐项定点）：#384 `2303.03106v2`；#432 `2308.01154v2`；#478 `2311.11482v2`；#495 `2312.06968v3`；#509 `2401.05561v3`；#525 `2401.10529v2`；#539 `2401.13138v2`；#546 `2401.13388v2`。#432 旧 HTML 404，优先精确 v1 PDF。无目录变化不证明无重要修订。
- New/Cross 建议校准：#59 分别测模型似然和读者后验信心（§4 Fig. 7，不等人机协作正确率）；#91 分开真实站点任务终态与 VLM 判定（v1 Tables 1–2，不能用 85.3% 判分一致度代替成功率或安全审批）；#296 的摘要命题被 v1 Tables 1、3 限定为累计消融的表示线性 probe，不是采样质量不退；#297 以非配对模态的模型权重为辅助输入训练、部署合并路径，反向层配对弱于同序，主证据为 ViT-B 识别而非 LLM 泛化；#309 需明确密度估计与温度/参数辨识是不同对象，作者 Gaussian mixture 的可辨识假设不直推 Top-k MoE。#180 的本文引用 2023 的项目公开材料；晚版官网只能辅助身份，须确认 01-26 前同核心正文或新增可比较实验。以上精确版取证只是首批之外的拟入校准材料，不暗改候选池或 Books 决定。

## 作者收束

- 关闭上文的具名 New/Cross 队列：#59/#66/#91/#107/#121/#130/#140/#141/#180/#246/#296/#297/#309 各有报告 §4 精确版、受控证据与限制；#205 [BayesPrompt v1](https://arxiv.org/html/2401.14166v1) Tables 2–4 仅在词表先验及四个关系抽取数据集上支持局部 prompt 改进，有额外训练成本，不改变更通用的推理或训练机制，不入选。#180 的[正式专利文本](https://patentimages.storage.googleapis.com/28/7f/8e/2ee32918bb6321/EP4535234A1.pdf#page=1)区分 2023 优先权与 2025-04-09 公布；作者当前官网版本含后续工作，不能代 2023 日期载体。在已查线索中没有早期同版的 LLaMA-2 重训和摘要对照，以当窗 New #180 归属具体证据；收到早期同正文/实验才核该项。#309 不以 Cross 位置单独定首公告：[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2401.13875) 的 v1 提交为 01-25 01:09:09Z，登记方 `arxiv.content`、`findable` 的 `registered=2024-01-26T02:07:24.000Z`。按同期分配时钟，最早界 01-26 01:00Z、最晚界 02:07:24Z，均在北京时间 01-26；这不是实测公告时刻。
- #384 RIQ [v1](https://arxiv.org/html/2303.03106v1) 与 [v2](https://arxiv.org/html/2303.03106v2) 逐版读率失真公式、Figs. 1–2 和 Table 1：删/重排拟合曲线，改 Table 1 的基线行（含有训练的 SuRP），实际配方仍是以偏差目标选择逐层精度及熵存储；新增对照只在定长图像识别，不支持基础模型执行、真实显存或服务效率，排除。#432 两版 [v1](https://arxiv.org/pdf/2308.01154v1)、[v2](https://arxiv.org/pdf/2308.01154v2) 的 PDF 均可读；小型算术模型达 95% 准确率的表值重跑且改变，核心仍是训练拟合定位与离散 token 表示的受控算术试验，不据其改大模型内部计算或部署判断。
- #478 Meta Prompting [v2](https://arxiv.org/html/2311.11482v2) 相比 v1 增添提示映射及保持合成的范畴论表述；把提示视作保结构映射是定义，未给在同预算对照下可实测、改变控制流的新增机制。#495 只有摘要措辞、#525 是数据表引用和提示表定位、#546 是作者项目链接；实际结果未发现新增。#539/#540 精确版本差分沿用上节。#509 TrustLLM 只核 v2/v3 聚合防御与评估口径，不提攻击复现；不把版本变化单独作新的防御成效或采用保证。#402/#493/#500/#533 完成母事件一次判断与当窗修订的分账，日期未移。
- Seed 官方[当年分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)按 `x-tt-locale: US/CN`、`article_type=1/2`、API token 到 `has_more=false`：论文 US 19+18+10（声明 52），CN 0+0+0（声明 52）；博客 US 2+0（声明 31）、CN 2+0+0（声明 43）。各返回行的 `PublishDate` 换 BJT 后无 01-26。MiniMax 读发行人在[公司大事记 p.2](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)的月级记录；只从转引查到 01-16 线索，非可验的当窗原件。以上不担保机构覆盖，恢复条件见 §5。

作者交接：报告 §4 的 RaLMSpec、ServerlessLLM 各有可独立走 PRE 的窄命题；§6 留给非作者，不登记共享写入通过。

### Learning Universal Predictors：旧代码工件与正文分开

- [DeepMind 当前出版条目](https://deepmind.google/research/publications/42394/)标 01-26，查看和下载链接分别指同一 arXiv ID 的摘要与 PDF，结构化字段也标为 arXiv；没有独立的 DeepMind 正文。另见 [ICML 正式稿](https://proceedings.mlr.press/v235/grau-moya24a.html)为后续出版，不回填本日。
- [作者固定 README](https://github.com/google-deepmind/neural_networks_solomonoff_induction/blob/b42a7028305bef0757e769df0754e54e164f7f01/README.md)的提交者时标为 2023-12-07T18:13:59Z；旧标题已说明 UTM 生成、CTW 比较和语言模型在三类任务上的方案，但论文入口仍是 `arXiv:TODO`，没有当日完整正文。[GitHub fork 记录](https://api.github.com/repos/HolbsMasTo/neural_networks_solomonoff_induction)的创建字段为 2023-12-29T22:49:45Z，[该 fork 截止创建时的提交历史](https://api.github.com/repos/HolbsMasTo/neural_networks_solomonoff_induction/commits?until=2023-12-29T22:49:45Z&per_page=4)含同一 SHA；当前公开状态不倒推当时的可见性或正文归属。Wayback 定点查询本轮返回 503，不能记为空结果。保留该代码与早期摘要线索，不合并为论文首次发布；报告 §5 的同期正文重开条件与日期不变。

### 独立复核重开 #489

- [2024-01-26 公告 #489](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new#item489)在 Replacement，身份为 `2312.00024`；[精确 v2 版史](https://arxiv.org/abs/2312.00024v2#submission-history)在相邻版之间记录 v2 提交 2024-01-24T20:52:07Z，以原榜归 01-26，不以提交时刻代公告。首轮仅列安全信号、漏审版本实质差额，现已补；未把原母事件或其后续版本移入本日。仓库定点搜索只找到 2024-07-20 发现记录中未深入的后来版本，不能代母事件；[v1 PDF](https://arxiv.org/pdf/2312.00024v1) §§5–6 / Table 1 的静态判断已在本日 §4 首审一次。
- 对读 [v2 §5.4 / Table 2](https://arxiv.org/html/2312.00024v2#S5.SS4) 和 §7：新增原不安全代码的 mock 功能测试结果，不是静态规则增强。按三模型分别用表中 Generated code、Verbalization、FDSP 三行做同列对照。尤其 Verbalization 的 CodeLlama 为 23.6%，FDSP 为 24.6%；正文 37.7%→34.9% 不能当 pooled 读数或逐样本回归率。只采用防御聚合，不保存样例或复现方法。
- 现文对照：Ch66 的存量行为/新义务同补丁分验与 mock/真实集成界限直接覆盖；Ch67 只管观察信号的测量含义，Ch78 另验实际执行的功能与安全，不新增 owner 或段落。此项状态为作者补审、待非作者确认；不是已有两处 Books POST 的对象，不能由它们代签整日。
