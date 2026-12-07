# 2024-09-19 Daily 原始筛选记录

源窗为北京时间 2024-09-18，等于 UTC [2024-09-17T16:00:00Z, 2024-09-18T16:00:00Z)。[日报正本](../../19/README.md)

## 公告和主题停止点

[原站 Wednesday 早回放 09-18 04:13:28 UTC](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new)和 [晚回放 13:22:00 UTC](https://web.archive.org/web/20240918132200id_/https://arxiv.org/list/cs/new)均实收 2,031,598 B，SHA-256 c64efa541b77e5b444ee028a3119e4f4822f6b7a71d7355d56a8a3f83c347967。原三栏 Wednesday, 18 September 的 407 New、58 Cross、234 Replacement，按 item1–699 提取主摘要链接后 699 个唯一身份。页面和 HTML 保存时间未作为每稿单独首发时刻。沿[当时官方规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，前一 EDT 20:00 公告对应北京 09-18。新稿归 exact v1，替换由公开栏日期及当前版本史原时间共同核。发号/注册一般落在 UTC 01:49:02–02:10:12 的本窗段。

[DataCite 注册查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-17T16%3A00%3A00Z+TO+2024-09-18T16%3A00%3A00Z%7D&sort=registered&page%5Bsize%5D=1000)按项目 client、registered 半开区间，HTTP 200，3,690,280 B，SHA-256 433f9ee4e61ff9521051c57d7e2ef86e06dba130d8f2f8b7870203c63c3e80a5，单页实含 889 个唯一 DOI。先尝试的每页 100 共 9 页元数据总 889，但并列注册秒附近翻页出现重复，合并只有 888；改用可单次返回全部的页长，解决遗漏及重复。347 条与项目 source registry 12 类相交，全部已在原榜，不扩大文章队列。下一日独立回放仅作定点日期，不将其计入本日。

以原榜题目与分类共同筛全文，不按全 CS 域逐篇做证据审阅。题目和邻近短语包括训练分工、低秩、FFN、偏好与不确定度、prefill/KV、调度、检索与归因、高分辨率视觉、图像/语音条件、Agent 评测与状态。补看带抽象名称的 AMEGO、OmniGen、KAT、NVLM；涉及软件可靠性的原稿只核防御评价与安全性决策，不迁入漏洞复现、攻击载荷或自动化外部执行。题目含混读完整摘要，潜在机制读准确版本的方法和关键评价。下面保留可重复定位的正式候选、代表性排除及已审修订。

## 具体机构和工程工件

- [Eureka 官方同期回放](https://web.archive.org/web/20240917165027id_/https://www.microsoft.com/en-us/research/blog/eureka-evaluating-and-understanding-progress-in-ai/)可读原 News，响应 39,150 B，SHA-256 33d7dba23c9bae773ab749b9b246e6d267b90d9934265e5edc80f944bfcb1c48，页面 datetime 2024-09-17T09:00:00-07:00、结构化 datePublished 2024-09-17T16:00:00+00:00，恰为本窗起点；当时 16:50:27Z 回放实有技术解释。原 PDF 名含 Sept-13 不能独立给公开日期，与 N35 exact v1 属一族，审去重后逐例回归与非确定性章节。
- [NVLM 项目页](https://research.nvidia.com/labs/adlr/NVLM-1/)标当地 09-17，HTML 日始 datetime 是 2024-09-17T00:00:00-07:00。页与 N403 同核，限定日期和作者概述。09-18 原榜正文给三形态、对照表及族内差异，使用这些独立实质实验，不把摘要日期当权重文件时间。[配套权重历史](https://huggingface.co/nvidia/NVLM-D-72B/commits/main)的首次 checkpoint 上传实际在 09-30T22:20:32Z；项目页现存的开放权重叙述不倒推全部分支当天上线。
- [TensorRT OSS v10.4.0 标签原页](https://github.com/NVIDIA/TensorRT/releases/tag/v10.4.0)给 2024-09-12T00:59:43Z；[TensorRT 同版本 PyPI](https://pypi.org/pypi/tensorrt/10.4.0/json)是 09-06T21:23:56.450452Z，[CUDA 12 bindings](https://pypi.org/pypi/tensorrt-cu12-bindings/10.4.0/json)的首 wheel 在同一天 UTC。官方 changelog 的 09-18 GA 标签作为独立发布说明，精读 Tensor 形式 Pad axes、Stable Diffusion 定向样例和运行限制。没有该日实际新增库工件或同配置 build time 定量可承接签核，区别同版 GA 说明、早实际包和 TensorRT-LLM。
- [Meta LlamaCoder 原案例](https://ai.meta.com/blog/together-ai-llamacoder)直说既有应用已发布超过一个月。Llama 3.1 405B 采用和下载量不支持当日代码、动作隔离或评测突破。[Google 次版 Dream Screen](https://blog.google/products-and-platforms/products/youtube/made-on-youtube-2024/)当期描述未来 Veo 集成，未推出即时可验证的技术正文与特定运行行为。[Ads 的区域广告工具](https://blog.google/products/ads-commerce/google-ads-ai-features-update-september-2024/)和教育资金按业务采用/资助关闭。
- [OpenAI News 同期回放](https://web.archive.org/web/20240917184913id_/https://openai.com/news/)实收 93,977 B，SHA-256 1779f9c2c90ef7953ad4dd35b88d8fc44e5491a3dc6664f9451d8b9de7336468。o1 前一首发和随后请求限额属于同族两种产品事件，限额不新增训练或推理证据。[Python v1.46.0](https://github.com/openai/openai-python/releases/tag/v1.46.0)和 [同版本 PyPI](https://pypi.org/project/openai/1.46.0/#files)首次工件约 09-17T18:23Z，即北京时间 09-18；[精确 #1707 patch](https://github.com/openai/openai-python/pull/1707.patch)在标准/legacy 响应封装从既有 x-request-id 填顶层 BaseModel，缺头可为空，嵌套对象不默认继承，序列化排除该元数据。是 SDK 可观测性入口变化，未给模型变化、分布式链路追踪或服务幂等保证。
- [Anthropic 09-16](https://web.archive.org/web/20240916144551id_/https://www.anthropic.com/news)与[09-19](https://web.archive.org/web/20240919181905id_/https://www.anthropic.com/news)邻档分别 32,042 / 31,927 B（gzip 表示），可读 Workspaces/Enterprise 窗前正控。Python SDK 对目标日期切片没有新上传。
- [Qwen 2.5-Coder GGUF 首个保存树](https://huggingface.co/api/models/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/tree/2ab9f8f42af0)实际含量化工件，提交日 09-18T14:05:01Z。必要的同期 public release 证据欠缺，仅作工作提交。官方系列文章为北京时间 09-19，Qwen2-VL 72B 首树和 09-18 README/许可证分角色。原树的分片、writer 版本、许可证与可测部署约束不能从后续目录归入本日。下窗须对精确官方内容判断不同家族与新贡献。
- Mistral [Pixtral 技术正文](https://mistral.ai/news/pixtral-12b/)与[服务公告](https://mistral.ai/news/september-24-release/)的作者机器日期是 09-17T02:00Z 与 03:00Z，均为北京时间 09-17，见[前窗的独立日期及证据记录](../daily-20240918/DISCOVERY.md)。本次曾查的[旧正文回放](https://web.archive.org/web/20240917170321id_/https://mistral.ai/news/pixtral-12b/)只证明前窗正文次日仍可读，不能移到本窗。更早 Pixtral 权重和 SDK 工件已有[对应原档](../../12/README.md#4-证据与知识整合)。
- Salesforce [SFR-RAG 作者文](https://www.salesforce.com/blog/sfr-rag/) JSON-LD 为 09-17T17:32Z，落本窗。公开文章的结构化 Observation、目标掩码、7 项 ContextualBench 和 FaithEval 三类对照，与[前窗已读 exact v1](https://arxiv.org/html/2409.09916v1)同组证据。文末 API 写后到计划，本次没有可用 API 的发布确认或独立技术对照，不重复入选。
- Hugging Face [SQL Console 作者文](https://huggingface.co/blog/sql-console)的[博客仓原公开合入](https://github.com/huggingface/blog/commit/106f1dc943bc91d0e32baa2f375e8626f8eefe00)是 09-17T16:09:25Z，落本窗。文章公开浏览器内 DuckDB WASM 对已有 Parquet 查询与导出，非 Parquet 的前 5GB 预转来自 Dataset Viewer，WASM 当时不支持 `hf://`，浏览器执行位置也不等数据本地存储。该文没有独立 LLM 或推理系统机制、受控成本证据，合入只证文章工件，关闭。
- [CogVideo 官方 PR #295](https://github.com/zai-org/CogVideo/pull/295)创建 09-18T06:47:03Z，正文在时间线上有编辑标志，公开说明称暂未完成 Diffusers 微调流程，计划开权重。[PR API](https://api.github.com/repos/zai-org/CogVideo/pulls/295)记录合并 09-18T16:06:31Z（BJT 09-19 00:06:31）、合入 f6b1ff42a745e08cae593f4cfa5338e5d2baba97。[整包补丁](https://github.com/THUDM/CogVideo/pull/295.patch)取得 11,498,641 B，SHA-256 ba838548f73eabe648346c823e14a0ffcf4fe0ff97adf48f346603413739f885，含 11 个非 merge 补丁。09-15 的 RIFE 0986403 早有确切开发分支公开事件，其余最终补丁包含 09-16–18 作者日期及创建后作者时间。仅保本窗正式公开 PR 的作者披露与后继合并日期，没有把整包变更断为 opening 时已全部可公开。取得可绑定 SHA 的当日原事件，只复核未覆盖的训练和推理实现序列。
- [KAT 作者当期 issue](https://github.com/CUHK-AIM-Group/U-KAN/issues/15)结构化时间 09-18T07:23:25Z 且精确链接 .10594。前序[作者仓固定 README](https://raw.githubusercontent.com/Adamdad/kat/03a319e5665/README.md)保存题名与设计概述但误连另一 arXiv ID，旧 repo authored 日期只判内容；当窗 exact-v1 给完整同形状 CUDA/标准 activation 性能和训练细节。模型替代不凭 README 复述。
- [OmniGen 作者较早仓固定 README](https://raw.githubusercontent.com/VectorSpaceLab/OmniGen/ab97e21f2e3/README.md) 09-17 作者日期含概述和样图，技术报告只为列表勾选、无正文链接，模型/代码/数据仍待放；原 Wednesday #376 正文才有可验证的完整 attention 条件、训练和受控结果。保持文件历史及早时点权限限制。

## 原清单和其他具名处置

- [N6](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item6) [2409.10524v1](https://arxiv.org/abs/2409.10524v1)。良性 CARLA 控制角落案例是固定仿真场景覆盖，未改变模型或通用测量机制；只保测试身份。
- [N10](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item10) [2409.10528v1](https://arxiv.org/abs/2409.10528v1)。现成 ImageBind 用于汽配图文聚类，音频查询少量线索，没有 controlled 表示变化。
- [N20](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item20) [2409.10542v1](https://arxiv.org/abs/2409.10542v1)。具名 SAM4MLLM 的 ECCV 关系，与早已公开的图像定位/集成对照分开；原候选的局部任务提升不足独立模型设计命题。
- [N25](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item25) [2409.10550v1](https://arxiv.org/abs/2409.10550v1)。复用真实社会图和 LLM 行为的社会仿真，未隔离 Agent 状态控制或可验证的执行可靠性。
- [N30](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item30) [2409.10555v1](https://arxiv.org/abs/2409.10555v1)。小卷积网的视觉 prompt 与受测图像任务相关，不能用训练数据/基础模型名作为 LLM 迁移机制。
- [N32](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item32) [2409.10561v1](https://arxiv.org/abs/2409.10561v1)。特定网络 DDoS 防护实验只判防御边界，口径依赖已有网络特征和局部模型，对照不支撑通用模型防护；不复现攻击。
- [N34](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item34) [2409.10563v1](https://arxiv.org/abs/2409.10563v1)。工业防御场景对现成 RL mask 与课程组合的比较，未支持跨环境可靠边界，止于防御评价。
- [N39](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item39) [2409.10574v1](https://arxiv.org/abs/2409.10574v1)。证券合约漏洞检测的评估线索限静态防御验证，不采用具体可利用样例和复现，现有结果不能产生独立系统增量。
- [N50](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item50) [2409.10597v1](https://arxiv.org/abs/2409.10597v1)。早停预测主要是受测扩散样本的分类代理，异常图样和阈值未给可分离的跨调度机制；workshop 属身份线索。
- [N87](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item87) [2409.10716v1](https://arxiv.org/abs/2409.10716v1)。现有视觉检测器的特定域在线检索适配，实际目标和检索处置局限于检测，没有通用上下文状态更改。
- [N89](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item89) [2409.10719v1](https://arxiv.org/abs/2409.10719v1)。有价值的非常规图像集仍难把人群主观判级分离为独立 VLM 机制，留测量范围。
- [N100](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item100) [2409.10737v1](https://arxiv.org/abs/2409.10737v1)。只确认静态分析与单元测试组合的防御评价，没有独立可用的实施或安全保证；不记录自动漏洞复现。
- [N106](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item106) [2409.10756v1](https://arxiv.org/abs/2409.10756v1)。仅核防御评价角色，同工件安全测试的结果不能外推出平台保障，不入选攻击或测试流程。
- [N138](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item138) [2409.10832v1](https://arxiv.org/abs/2409.10832v1)。局部机器人路径规划的偏差现象，实验限导航台架，未足以改变 VLA 技术链。
- [N215](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item215) [2409.10997v1](https://arxiv.org/abs/2409.10997v1)。具体 QA 证据冲突集，单项分数限当前任务，模型系统边界未有足够独立控制，通用不足或当攻击不采用。
- [N229](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item229) [2409.11026v1](https://arxiv.org/abs/2409.11026v1)。提示混淆标题与摘要并不支持本项目可采用的独立防御证据，忽略规避技术。
- [N282](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item282) [2409.11149v1](https://arxiv.org/abs/2409.11149v1)。可配置评测聚合报告，未提供不同定义产生可比较改变的主线设计证据。
- [N297](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item297) [2409.11190v1](https://arxiv.org/abs/2409.11190v1)。代码生成 Agent 的组合尝试与有限可行性，缺同预算比较区分运行、测试和生产适用，留作者任务边界。
- [N309](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item309) [2409.11219v1](https://arxiv.org/abs/2409.11219v1)。图像遗忘设定与现有去噪组合，不能将作者评测代理当删除证书，未见足以证明真实删除的对照。
- [N318](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item318) [2409.11232v1](https://arxiv.org/abs/2409.11232v1)。有限随机 K-SAT 输出不能区分内源求解与外部工具，o1 家族此前确证，本稿不支持模型来源归因。
- [N335](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item335) [2409.11258v1](https://arxiv.org/abs/2409.11258v1)。明确侧信道攻击，不入选。
- [N347](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item347) [2409.11279v1](https://arxiv.org/abs/2409.11279v1)。家务代理的检索示例与旧 planner 组合，未提供独立检索控制或真实环境结果，止于测试任务。
- [N356](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item356) [2409.11295v1](https://arxiv.org/abs/2409.11295v1)。明确环境注入和隐私攻击，不采用攻击能力提升、实验复现或载荷。
- [N377](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item377) [2409.11353v1](https://arxiv.org/abs/2409.11353v1)。幻觉工具的包装与评估介绍，现有指标/操作组合未改变拒答或外部证据验证边界。
- [N385](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item385) [2409.11365v1](https://arxiv.org/abs/2409.11365v1)。只读防御总体信号。提示与内部校准在指定测试的安全分数无通用保证，缺独立稳健性与部署对照；不采用攻击内容。
- [N401](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item401) [2409.11393v1](https://arxiv.org/abs/2409.11393v1)。框架重新命名单个 Agent 核与模块，缺隔离真实控制变量的作用验证。
- [N405](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item405) [2409.11404v1](https://arxiv.org/abs/2409.11404v1)。阿语方言/文化评测扩展有效覆盖，但有限任务对照不改变模型设计或判分机制，页内指标不转为长期技术命题。
- [R481](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item481) [2304.05930v3](https://arxiv.org/abs/2304.05930v3)。与 v2 标题/版权等元信息组变化，方法、主对照表和主段相同；期刊扩充来自此前版本。
- [R488](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item488) [2306.13002v4](https://arxiv.org/abs/2306.13002v4)。对读 v3，删比较相关工作议段及增加致谢，本版未变 kernel/评价。
- [R491](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item491) [2308.11295v3](https://arxiv.org/abs/2308.11295v3)。与 v2 抽取正文逐行相同，原榜有版本更新而没有新方法/控制。
- [R513](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item513) [2312.05272v3](https://arxiv.org/abs/2312.05272v3)。从 v2 到 v3 改会议格式，附录给既有 GenQ 的参数与 prompt 样例，量化对照/原过滤机制仍沿用，未作新家族。
- [R516](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item516) [2312.13322v2](https://arxiv.org/abs/2312.13322v2)。ICC 复排和案例压表，HPC corpus、AST 本地语义处理、代码补全测量角色同旧 v1；本窗非 v3。
- [R542](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item542) [2403.12958v2](https://arxiv.org/abs/2403.12958v2)。与 v1 核 WikiSpan、NewsSpan、去重窗口及 C4/DatedData，对照和有效 cutoff 与日期标注差早已有，重排和措辞不提出新机制。
- [R553](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item553) [2404.07066v4](https://arxiv.org/abs/2404.07066v4)。精确 v4 原 PDF 对读 v3 的关键概念层实验及抽取方法，已有深度代理与任务边界；未把后到 v5 的更长更新当本窗修订。
- [R588](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item588) [2406.15796v3](https://arxiv.org/abs/2406.15796v3)。独立对读 exact [v2](https://arxiv.org/html/2406.15796v2) 与 [v3](https://arxiv.org/html/2406.15796v3)，Fig.2–3 和 Tables 2、7 的替换率、覆盖、探测轮数及主要实验在 v2 已有。v3 调整构造集术语和方法论述，未形成新的可独立采用实验。关闭，不从合成评估推真实删除保证。
- [R591](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item591) [2407.00454v2](https://arxiv.org/abs/2407.00454v2)。精确 PDF 新增少样本及另一底座案例，基本自译/原语料保留的已知机制不变；额外数值不扩展低资源语种外可控结论。
- [R603](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item603) [2407.09053v2](https://arxiv.org/abs/2407.09053v2)。精简/重排早版本的仿真与实机导航，关键选点和目标分支仍在，限原台架，不计新控制机制。
- [R616](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item616) [2408.08567v3](https://arxiv.org/abs/2408.08567v3)。对读 v2–v3 变动在平滑/非相干参数和理论叙述，未变采样身份或证明可用于不同实际模型的评价。
- [R632](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item632) [2409.04652v2](https://arxiv.org/abs/2409.04652v2)。与 v1 单一片段修订给特定公平估计对比口径，原研究特意略去同态加密进行数值对照，不产生密码学或通用系统保证。
- [R633](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item633) [2409.04867v2](https://arxiv.org/abs/2409.04867v2)。转置输出和多层对比术语/图重排，v1 已有 entropy/视图/头消融，两版本主线同观察。
- [R635](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item635) [2409.05486v2](https://arxiv.org/abs/2409.05486v2)。官方版本历史标权限撤回，同时属 AI for Science 范围外；只保身份，不使用任何撤回正文。
- [R638](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item638) [2409.06173v2](https://arxiv.org/abs/2409.06173v2)。原榜标与 .2403.17125 的 text overlap。相同作者早稿测试情绪 ICL 与 prior，新稿使用 CoT 选择及文本变体，二者不是独立复证；精确 v1/v2 只变题下概述一段，无新测量、撤回或依赖删除。保 [09-12](../../12/README.md#4-证据与知识整合) 的受控 CoT 命题，明确共同先验和人群，不重复评分。
- [R644](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item644) [2409.07841v3](https://arxiv.org/abs/2409.07841v3)。对读 v2 原正文逐行相同，限当时声码器任务和版本事实。
- [R647](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item647) [2409.08330v2](https://arxiv.org/abs/2409.08330v2)。对读 v1 正文逐行相同，不能因版号或标题重新收。
- [R665](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item665) [2409.10033v2](https://arxiv.org/abs/2409.10033v2)。代码修复 benchmark 定点核对 QuixBugs 的成功/长度/思考时间，v1 已有对应口径，无研究价值足够的新对照，避免由小程序集宣称生产质量。
- [R672](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item672) [2409.10482v2](https://arxiv.org/abs/2409.10482v2)。同附名诗句补全文本例子、强化平滑逼近类比，v1 早已相同任务与表，简单 pass 不能判定普遍 LLM 记忆对象。

## 目录与停止

- [字节 Seed 论文 API 年份切片](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)按公开界面 US 地区，0/20/40 三页 19/18/10，total=52，尾页结束。[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)首批两篇，20 和 40 无条目，声明 total=31。[Seed-Music 演示页](https://seed.bytedance.com/en/seed-music)署 09-18，后于 [09-17 cs.SD New #2](https://web.archive.org/web/20240917102717id_/https://arxiv.org/list/cs.SD/new#item2) 的 v1。演示只支持作者给定样本与展示角色，未提供独立的预算、误差或新的控制协议，日期不回填早目录或重复评分。
- [MiniMax 英文末段](https://www.minimax.io/api/news?page=9&locale=en)和[中文末段](https://www.minimax.cn/api/news?page=9&locale=zh)各 5 条，第 10 页为空。两目录可见最早为 2025-02-09 与 2024-10-23；早海外产品与 API 日期需要同期原站/SDK，不用现有技术博客与组织定位当天零命中。
- Google Research 年档 730 条且日级窄检不可用。FAIR 本窗附近可读归档 HTTP 200、48,630 B gzip，仅精选。Z.ai Research 可见页面与产品发布日志不恢复 2024 年技术目录，Baidu ERNIE 现博客和千帆历史也只支持可见的后到记录。定点主干查询只覆盖该分支实际截面。
- 腾讯混元整源和既知已明确停止的 OpenReview 不访问，不扩换来源。恢复范围见 [正本 §5](../../19/README.md#5-缺口与下一步)。

## Moshi 技术正文归属

[7 月 3 日 Kyutai 演示公告](https://kyutai.org/blog/2024-07-03-meet-moshi/)公开双工体验、集成语音文字和后续技术公开计划。9 月的 [Kyutai 发布原文](https://kyutai.org/blog/2024-09-18-moshi-release/)列 Moshi / Helium / Mimi 技术与发布信息，[作者同步帖](https://x.com/kyutai_labs/status/1836427396959932492)原嵌入返回 200，帖 ID 时间是 2024-09-18T15:29:45.263Z；[当期 15:34:16Z 仓库](https://web.archive.org/web/20240918153416id_/https://github.com/kyutai-labs/moshi)的固定 README `843f63bf…` 已指向技术 PDF。[15:38:28Z PDF 回放](https://web.archive.org/web/20240918153828id_/https://kyutai.org/Moshi.pdf)得到 2,911,771 B、66 页、SHA256 `73e9b6ad60b238028669a1422e15568e8506ad32a02c70c62e556405ade13100`。三证据时间在 16Z 前，即仍属于北京时间 09-18。PDF 元数据的创建时点只说明该工件，不能独立用作发布时刻。

[10-02 原榜 Cross #395](https://web.archive.org/web/20241002020929id_/https://arxiv.org/list/cs/new#item395)的 [arXiv exact v1](https://arxiv.org/pdf/2410.00037v1)为 4,694,312 B、66 页和 SHA256 `a687144cc77bea86b0c60ae800ccb1d3e0816033fa5c7960388fe29a0dbfcfac`。PDFKit 文本袋约 29.5k 词，作者、书目、空格、arXiv 印记和分页读取顺序导致少量差别。对照原文 §§3.3–3.7、5.3–5.7 的架构、码层延迟、指标及结论未见实质差异。本窗采用最先可核的完整技术正文，后到 arXiv 不再评分。[10-03 同族核对](../../../10/_sources/daily-20241003/SOURCE_EVIDENCE.md#具名版本与发布)
