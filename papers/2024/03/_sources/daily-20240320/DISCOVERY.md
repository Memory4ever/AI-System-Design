# 2024-03-20 历史 Daily：原始来源与筛选

检查执行：2026-12-03 08:20～08:28（北京时间，主体核查）；目标窗为北京时间 2024-03-19，UTC 半开区间 `[2024-03-18T16:00:00Z, 2024-03-19T16:00:00Z)`。只查本日 Daily 到期源和实际触发，不扫描 Weekly、不使用 arXiv Catchup。公开事件、上传、登记和检索发生时间各自保留。

## 每日机构来源

| ID | 实际入口、边界与停止 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)的 03-18～03-21 段：03-18 07:00Z 的三条客户案例和 03-21 07:00Z 的软件案例夹住目标窗，无 03-19 主线研究原件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news)及官方域有界补检，核 [Claude 3 Haiku](https://www.anthropic.com/news/claude-3-haiku)原发 03-13，不把 Claude 3 家族或现行资料更新时间当新增。 |
| SRC-GOOGLE-AI | [DeepMind Blog p9](https://deepmind.google/blog/page/9/)三条 2024-03 条目和[Google Research 3 月归档](https://research.google/blog/2024/03/)的 03-18、19、20 相邻。03-19 [ScreenAI Blog](https://research.google/blog/screenai-a-visual-language-model-for-ui-and-visually-situated-language-understanding/)与 [2402.04615v1](https://arxiv.org/abs/2402.04615v1)同一模型和评测数据：PaLI 加 flexible patches、元素标注后生成任务、三套数据在早稿题摘已有；[作者数据仓库](https://github.com/google-research-datasets/screen_annotation)只为资料身份补检。早稿 v1 提交 02-07 06:42:33Z，[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2402.04615) findable 登记为 02-08 02:34:45Z，公告日程给 02-08 01:00Z 最早，整个区间在 02-08 BJT。3 月作者宣讲不再次立模型事件；没有发现足以立项的独立新评测协议。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Blog p8](https://ai.meta.com/blog/?page=8)和定点官方域。03-14 [PerCo](https://ai.meta.com/research/publications/towards-image-compression-with-perfect-realism-at-ultra-low-bitrates/)与 03-20 [SceneScript](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/)均不当作 03-19 公告；后者日级原标签 03-20，只路由。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)和 02-04 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)至 03-28 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/)入口切片，未发现目标日原件。 |
| SRC-DEEPSEEK | [官网及 News](https://www.deepseek.com/news)、[API 更新](https://api-docs.deepseek.com/updates/)及[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL)、[DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)早期项目；作者初稿/发布早于本窗，当前 API 更新不充当完整 2024 历史。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[官方组织](https://github.com/orgs/MoonshotAI/repositories)定点历史与官方域 `Kimi / 200万 / 2024年3月18–19日`。03-19 转述所指的 200 万字内测均指向 03-18，而非 03-19 技术首发；只作窗外线索，不赋予无损利用、模型原理或可用容量。Counting-Stars 由 arXiv 原稿处理，不作为公司发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问暂停、等价或不可分割材料；不将授权缺少写作无命中。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，以 [DevDay](https://www.zhipuai.cn/zh/news/8)、[GLM-4 作者项目](https://github.com/zai-org/GLM-4)、[发布说明](https://docs.z.ai/release-notes/new-released)核早期闭源发布与随后公开权重先后；未见本窗具名研究新事件。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)和[作者组织](https://github.com/orgs/ByteDance-Seed/repositories)；公开目录请求限定 2024、`count=20`、`order_desc=true`、英文 header `x-tt-locale: US`。[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)页 token 0/20/40 返回 19/18/10 条、总数 52，最后一页 `has_more=false`；[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)页 0/20/40 返回 2/0/0、总数 31，20 起 `has_more=false`。可见相邻论文目录 BJT 日 03-10（ID 220，`1710000000000`）／03-20（ID 75，`1710864000000`），不能从目录录入字段推出论文首次公开；本窗不可见条目隔离，不作零。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 作者项目](https://github.com/PaddlePaddle/ERNIE)与技术报告/原发条目定点 03-18～03-20；4.0 是 2023 发布，不能补成 2024-03-19，现行博客可见历史不连续。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/)、[首代作者项目](https://github.com/XiaomiMiMo/MiMo)与[首代技术报告 v1](https://arxiv.org/abs/2505.07608v1)定位到 2025，本窗不适用。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[作者组织](https://github.com/MiniMax-AI)与[abab6.5 作者原发](https://www.minimax.io/news/abab65-series) 04-17；中英文现存博客不证明完整历史，在有界主题补检内未见当窗具名技术发布。 |

辅助发现：限官方域精准日期与主线用词，`"March 19, 2024" (LLM / model / training / inference / multimodal)` 按主要机构分组，Kimi 补中文 03-18/19，GTC 只取技术原发（硬件互联、部署边界、执行后端）和明确对应版本；不扫下游客户案例或整个会议日程。没有另外启动其它会议或工程来源的全量扫描。

## arXiv 当日主题扫描

[官方 CS 公开榜捕获 20240320000622](https://web.archive.org/web/20240320000622id_/https://arxiv.org/list/cs/new)页眉标 `Tue, 19 Mar 24`，New/Cross/Replacement 区为 797/106/585；HTML SHA-256 `264853da0c8aec217be4620bd074ef7f9dd71b4fe9d1707fd619fd621552cfb9`。[公开日程与发号规则](https://info.arxiv.org/help/availability.html)把 EDT 周一晚公告归于周二榜，该日期为 BJT 03-19；捕获时间是榜后取样（BJT 03-20 08:06:22），不是发布日期。使用原榜所有三段作只读原始发现；1488 不是候选或逐项关闭队列。同 ID 跨类只核一次；Replacement 以当时事件精确版本对前版，后版提交不能回填。

先按 `cs.CL/LG/AI` 的架构/预训练/数据分配/对齐/上下文/agent 能力，`cs.DC/AR/PL/OS/PF` 的推理、GPU/CPU 异构、并行/编译和端侧恢复，`cs.CV/RO` 的通用多模态、生成、世界模型/VLA，`cs.IR/MA` 的检索、路由、合作计划筛 title/subject，辅以模型名、`caption/vision-language`、`morpheme/byte`、`decoding/cache/serving/recompute`、`episodic memory/reachability`、`adapter/in-context learning/few-shot`、`guidance/domain randomization` 及这些入口附近相关标题查漏。New、Cross、Replacement 均到同一榜相应段末，含 CL 外系统小类定点扫；候选读题名及完整摘要，再查精确正文与对应实验，不按关键词自动纳入。非计算系统的任务/机制特异性、研究阶段暂缓、授权排除与安全范围不足均不扩展。

首批 PRE（主会话）：确认 MYTE 词元与语种成本、可观察 context 条件、FastDecode 算随状态而非产品速度、端侧 chunk 恢复、Larimar 学习式记忆读写的准入轴；认可冻结 VQA 的反排名设计证据、Counting-Stars 首版与后期修订分离、配对多样性和 RouterBench 的成本质量反证。车辆路由举例、图像质量与 StateFlow 的任务化工作流是否带通用增量，按决定性正文另判。厂商 GTC 原件仅确认架构、接口和明确版本；第三方聚合/比较不采。

### 代表排除及校准记录

| 身份 | 处置依据 |
| --- | --- |
| [2403.10795](https://arxiv.org/abs/2403.10795v1) / [2403.10854](https://arxiv.org/abs/2403.10854v1) | 完整摘要：前者以既有 text-to-code 与反馈策略测车辆路线，后者分心理物理视觉质量刺激协议测现有模型；缺跨任务的执行或评估合同变化。 |
| [2403.11322](https://arxiv.org/html/2403.11322v1) | §§3–4 划分固定状态、输出规则与转移，本窗作者比较主要为有限任务和不同流程/调用，不识别“外置状态机本身”带来的能力变化；未经对照部分不采用，不复述工具动作。与 09-17 的实质 v5 证据事件不同。 |
| [2403.11793](https://arxiv.org/abs/2403.11793v1) / [2403.11810](https://arxiv.org/abs/2403.11810v1) | ARC 过程标签可作题型诊断但不建立过程标签相对客观结果的独立有效性；后者是隐喻理解任务语料。均不作为跨机制证明。 |
| [2403.11366](https://arxiv.org/html/2403.11366v1) | JORA §§3–4。组合 JAX JIT 和相关张量分片于 LoRA；性能对照更换运行时/分片/数据路径，未单独定位新并行或通信原语、增量正确性或净成本。精确代码仅称将公开；不是因为没有代码自动排斥，而是现有证据与机制叙述不足以改变选型。 |
| [2403.10799](https://arxiv.org/html/2403.10799v1) / [2403.11621](https://arxiv.org/html/2403.11621v1) | 代表局部结构裁剪/微调：前者在层/子结构已有估计量间做局部自适应、后者以任务梯度等信号挑神经元更新；所报主要是模型/任务点准确度，未在可比较的训练或 kernel/端到端条件中确立可迁移粒度边界。不给取消全参训练或部署加速结论。 |
| [2403.11299](https://arxiv.org/html/2403.11299v1) | 训练附加图像提问支路与增强视觉表示、数据来源和质量共同变化。§4.4 局部结果不足以区分新读口或证明原表示无法承载信息；可作后续证据线索，不把自动补任务当机制必然。 |
| [2403.10913](https://arxiv.org/abs/2403.10913v1) / [2403.11522](https://arxiv.org/abs/2403.11522v1) | 变形注意力的采样专用视觉加速和通用 polyhedral 编译；结合题摘未见对本窗口 LLM/主线视觉基础模型的工作负载、数据布局或执行约束产生可验证的增量。 |
| 授权及安全范围 | 不打开用户指定暂停单项、等价入口及不可分割材料，无法作科学或零命中判断。仅范围审查的暂缓领域与不安全操作材料不提取方法、流程或复刻细节。 |

## NVIDIA 按需与表外技术原件

- [GTC 厂商日程](https://nvidianews.nvidia.com/news/see-the-future-at-gtc-2024-nvidias-jensen-huang-to-unveil-latest-breakthroughs-in-accelerated-computing-generative-aiand-robotics)列 03-18 13:00 San Jose（PDT，UTC−7）= 03-19 04:00 BJT。[官方录播](https://www.youtube.com/watch?v=Y2F8yisiS6E)及[当日 slide deck](https://s201.q4cdn.com/141608511/files/doc_events/2024/Mar/18/NVIDIA_GTC2024-Keynote.pdf)证明确有公开 event；不是每份新闻稿的上线时间。Blackwell/NVLink 同属一个宣布家族；2024-03-18 是 [Blackwell 新闻稿](https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing)的原始日期标签，本文归属的是已知在 BJT 03-19 的 keynote 演示。只记录架构形态与 scale-up 的交付边界，不迁入后发技术或实际 GA。
- [NIM 技术公文](https://developer.nvidia.com/blog/nvidia-nim-offers-optimized-inference-microservices-for-deploying-ai-models-at-scale/)原 HTML `article:published_time` 与 JSON-LD `datePublished=2024-03-18T22:00:00+00:00`（03-19 06:00 BJT），`dateModified=2024-06-03T15:44:17+00:00`，只用可与当时 [Newsroom](https://nvidianews.nvidia.com/news/generative-ai-microservices-for-developers)交叉定位的包装、开发入口、框架与发布边界。不把后来页上生成的摘要或现行文档当当窗功能。广泛可下载以 [06-02 厂商公告](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-NIM-Revolutionizes-Model-Deployment-Now-Available-to-Transform-Worlds-Millions-of-Developers-Into-Generative-AI-Developers/default.aspx)另立版本/可用性范围，不混到当窗。
- SRC-TENSORRT-LLM：[开发分支说明 #1316](https://github.com/NVIDIA/TensorRT-LLM/discussions/1316)原 HTML `relative-time datetime=2024-03-19T09:43:53Z`；默认分支当窗提交 API 返回 [66ca3378](https://github.com/NVIDIA/TensorRT-LLM/commit/66ca3378c61efa3154ed34a48cfc362351405eef)，committer 时间 `2024-03-19T09:36:42Z`，与公告在同一 BJT 自然日。仅核执行接口、构建输入与采样默认/参数纠错，不扫其它 release 条目或整个 Triton backend。 [v0.9.0 API](https://api.github.com/repos/NVIDIA/TensorRT-LLM/releases/tags/v0.9.0) `published_at=2024-04-16T04:38:00Z`，不当同一公开事件。Triton 指推理服务器后端，不是同名 kernel 编译器。

## 修订筛选

原榜 Replacement 的 `#item` 是当时三段连续公布序号，不从后来 vN 编号反推。对 title/subject 有确切主线信号的 vN，只核版本历史、变更位置及受影响方法或实验，不遍历原史。实质 Δ 的证据位置已写入日报 §4；下表保留复核入口。评分只给新的家族事件，不重复计旧版得分。

| 原榜 | 精确对读 | 判断 |
| --- | --- | --- |
| #1048 | [2306.13063v1](https://arxiv.org/html/2306.13063v1) → [v2](https://arxiv.org/html/2306.13063v2) | 增同采样预算的诊断、白盒参照，读出选择改变，保留。 |
| #1064 | [2307.06945v2](https://arxiv.org/html/2307.06945v2) → [v3](https://arxiv.org/html/2307.06945v3) | 对以该版可引用证据范围有影响：移除 v2 的 reranking 与扩展口径，保留为证据缩减。 |
| #1071 | [2307.12950v2](https://arxiv.org/html/2307.12950v2) → [v3](https://arxiv.org/html/2307.12950v3) | 追加 held-out 判别器、长度与多样性、部分人工混入对照，保留。 |
| #1089 | [2308.13137v2](https://arxiv.org/html/2308.13137v2) → [v3](https://arxiv.org/html/2308.13137v3) | 新增不对称 W/A 位宽 slice；旧 Falcon/小 calibration set 不重记。 |
| #1093 | [2308.16512v2](https://arxiv.org/html/2308.16512v2) → [v3](https://arxiv.org/html/2308.16512v3) | MVDream 的多视图条件、训练路径及核心多视图对比保持，摄像头和数据措辞调整，未见新的机制/关键对照，关闭。 |
| #1113 | [2309.11235v1](https://arxiv.org/html/2309.11235v1) → [v2](https://arxiv.org/html/2309.11235v2) | 加类数据规模和类标记消融、评估器一致性，保留。 |
| #1119 | [2309.13345v1](https://arxiv.org/html/2309.13345v1) → [v2](https://arxiv.org/html/2309.13345v2) | 原榜版本对应 03-17 提交，不用 03-19 BJT 白天提交的 v3；v2 新增长文场景分项，保留。 |
| #1131 | [2310.00754v1](https://arxiv.org/html/2310.00754v1) → [v2](https://arxiv.org/html/2310.00754v2) | 增数据和 POPE/MME、caption 指标读数，用于限定效果，保留。 |
| #1136 | [2310.01382v1](https://arxiv.org/html/2310.01382v1) → [v2](https://arxiv.org/html/2310.01382v2) | 增强量化和 prompt few-shot 对照，保留。 |
| #1164 | [2310.08754v3](https://arxiv.org/html/2310.08754v3) → [v4](https://arxiv.org/html/2310.08754v4) | 主体同 2.6B 预算，新增不同 tokenizer 代理与任务结果的关联读出，保留。 |
| #1182 | [2310.14566v3](https://arxiv.org/html/2310.14566v3) → [v4](https://arxiv.org/html/2310.14566v4) | HallusionBench 增 acknowledgement、版式；对读困难样本、指标和实验表未见新增实质，关闭。 |
| #1187 | [2310.16450v1](https://arxiv.org/html/2310.16450v1) → [v2](https://arxiv.org/html/2310.16450v2) | 新模型与三类位置外推诊断，保留；v3 尚在未来日期。 |
| #1193 | [2310.17513v2](https://arxiv.org/html/2310.17513v2) → [v3](https://arxiv.org/html/2310.17513v3) | 理论使用层组/非均匀预算、尺寸附录与初始化实验的解释范围变化；不另评分，也不采用任意底座阈值。 |

## AnimateDiff-Lightning 首公开归属

[HF 作者主支提交 API](https://huggingface.co/api/models/ByteDance/AnimateDiff-Lightning/commits/main)返回：03-19 12:58:46Z 初始化、13:26:04Z 权重、13:41:29Z [4b274fa Add report](https://huggingface.co/ByteDance/AnimateDiff-Lightning/commit/4b274fa422aed5e70c0a4f1680cd34e8aa6544b9)、13:50:56Z [d5d4ce8 首个 readme](https://huggingface.co/ByteDance/AnimateDiff-Lightning/commit/d5d4ce858dd786fdbac44db884fa81db478cbe2c)。[对应树](https://huggingface.co/api/models/ByteDance/AnimateDiff-Lightning/tree/4b274fa422aed5e70c0a4f1680cd34e8aa6544b9)和[报告 PDF](https://huggingface.co/ByteDance/AnimateDiff-Lightning/resolve/4b274fa422aed5e70c0a4f1680cd34e8aa6544b9/animatediff_lightning_report.pdf)可无登录下载；与 [arXiv:2403.12706v1 PDF](https://arxiv.org/pdf/2403.12706v1)均 11 页、PDFKit 全文输出逐字节相同，文件哈希不同（HF `624f6d1643cb9ad8c416728e73935bb4137043b7044c9ad88b6766a17abb16a5`，arXiv `e23b8ca6e70d3aab62575bc78307f71d7923e593041b253385fc26d3b5749d38`）。采用结论只限核心文本同一，不声称位级 PDF、图/媒体一致或运行权重已测试。

提交字段不能确定历史上何时可匿名读取。[CDX 03-19～20 200 捕获](https://web.archive.org/cdx/search/cdx?url=huggingface.co%2FByteDance%2FAnimateDiff-Lightning%2A&from=20240319&to=20240320&filter=statuscode%3A200&output=json&limit=12)的首个同项目公有页面 [20240320152639](https://web.archive.org/web/20240320152639id_/https://huggingface.co/ByteDance/AnimateDiff-Lightning)是 BJT 03-20 23:26:39；这不是首发时刻。官方项目/精确日期补检只得到同一作者 Git 历史与后置索引，无截止 03-19 16:00Z 前的独立匿名可见凭据。[arXiv 版](https://arxiv.org/abs/2403.12706v1) v1 03-19 13:08:54Z 是提交，[下一份公开榜](https://web.archive.org/web/20240321000227id_/https://arxiv.org/list/cs/new)对应 BJT 03-20；不因 arXiv 提交时间接近 HF report 而缩短对公众可见区间。故保留 03-19/03-20 归属待证，不进入本窗候选或 Books。精确重开只需找到跨日线前的作者公共原件、当时无登录捕获或可靠可见性日志。
