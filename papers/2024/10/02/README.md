# Daily Research — 2024-10-02

**规范：** V3
**窗口：** 2024-10-01 ～ 2024-10-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:47:57+08:00

## 1. 结论

- **训练目标与样本来源。** [Online DPO](https://arxiv.org/html/2409.19605v1) 保持同个偏好目标，按配对的局部斜率改变精确优化速度；实际含噪和开放生成的条件有区别。[MIDAS](https://arxiv.org/html/2409.19044v1) 则改变浅层到深层的训练路径，近似损失不能替代能力评价。
- **表示与服务成本。** [MM1.5](https://arxiv.org/html/2409.20566v1) 分查分辨率、数据和训练阶段，[RRS](https://arxiv.org/html/2409.20361v1) 分开 channel 与 spike 的低精度费用，Whisper 的转写语料与翻译边界按发布证据读。
- **当日部署与评价。** Vertex 把动态搜索作为公开服务资格，控制效果仍依据实际任务。原榜 744 New、92 Cross、506 Replacement，有 55 个候选家族，其中 19 深入、35 标准、1 已关闭。Books 1 整合、4 已有覆盖，其余仅报告，OpenAI DevDay 的历史公告时钟冲突独立隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[API 历史](https://developers.openai.com/api/docs/changelog)、[当年 DevDay](https://openai.com/devday/2024/)与 exact [Whisper v20240930](https://github.com/openai/whisper/releases/tag/v20240930)。 | 受阻 | Whisper 双发布渠及模型已证。DevDay 当前 RSS 与历史事件时钟的具体冲突见 §5。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API log](https://docs.anthropic.com/en/release-notes/api) 09-10→10-03→10-08。 | 受阻 | 同期 10-02 News 实得仍以 09-19 为最新。当前 API 界可读，原研究日期索引未恢复。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/page/4/)、[研究 2024](https://research.google/pubs/?category=2024)、[Gemini 变更](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex Release Notes](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 09-24→10-01→10-04。 | 受阻 | Vertex 动态 Search 的 GA 事件已证；DeepMind/Google Research 余下日期未逐日披露。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[News 第10页](https://ai.meta.com/blog/?page=10) 09-24→10-09 和 [Meta Engineering 9月](https://engineering.fb.com/2024/09/)。 | 受阻 | 09-30 DTC 与 10-02 MetaLearner 两侧边界，细粒度旧研目录有限。 |
| SRC-QWEN | [博客第5页](https://qwenlm.github.io/page/5/)和[第6页](https://qwenlm.github.io/page/6/)读 09-19→11-12、[VL 主支](https://github.com/QwenLM/Qwen2-VL/commits/main/?since=2024-09-30&until=2024-10-02)、[72B GGUF 原历史](https://huggingface.co/api/models/Qwen/Qwen2.5-72B-Instruct-GGUF/commits/main)。 | 受阻 | 已读公开版本段，Qwen2.5/VL 已有 Sep 家族，当前索引无法恢复旧范围内其他工件。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)及[全期变更](https://api-docs.deepseek.com/updates/) 09-05→12-10。 | 受阻 | 当前 API 日期覆盖，旧研究目录无当日切片。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[组织](https://github.com/MoonshotAI)、[官方具日技术史](https://platform.kimi.com/blog/posts/changelog) 08-28→09-30→11-04。 | 已检查 | 09-30 联网搜索在相邻日报，未重复计入。 |
| SRC-TENCENT-HUNYUAN | 用户授权停点保持整个来源。 | 受阻 | 只有用户解除停点后重开当日身份，不请求。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方新闻 p3](https://www.zhipuai.cn/zh/news?page=3) 09-12→10-28、[API](https://docs.z.ai/release-notes/new-released)、[CogVideo 窗口 PR](https://github.com/zai-org/CogVideo/pulls?q=is%3Apr%20updated%3A2024-09-30..2024-10-02)。 | 受阻 | 三 PR 读尽，#379/#383 main 事件只是已先公开局部路线合入；历史 Research 条目日档未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[目录](https://seed.bytedance.com/en/public_papers)和[2024 官方目录类型1](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)、[类型2](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)分页 0→20→40→60，定点复取 `x-tt-locale: US`。 | 受阻 | 实返论文 47/52、博客 2/31，仍有缺额。HybridFlow 此站目录元字段跨到后窗，exact arXiv #141 独立采用。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)、[发布页](https://github.com/PaddlePaddle/ERNIE/releases)和 [sitemap](https://ernie.baidu.com/sitemap-0.xml)。 | 受阻 | 当期技术目录缺失，后代工件与 sitemap 不证旧候选。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [一代精确稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 当前登记 MiMo 系列起于 2025。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[技术 Blog](https://agent.minimax.io/docs/techblog)、公开 news 双语 p9–10 及[组织](https://github.com/MiniMax-AI)。 | 受阻 | 目标日或能界定日期的原研究记录未恢复，现代回顾不填旧证。 |
| SRC-ARXIV | 两份同 SHA [19:34 UTC](https://web.archive.org/web/20241001193459id_/https://arxiv.org/list/cs/new)和[23:38 UTC](https://web.archive.org/web/20241001233850id_/https://arxiv.org/list/cs/new)原网页，内部 Tuesday 1 October 2024。与 DataCite 原两页和两端旧/后来公告对读。 | 已检查 | New 744、Cross 92、Replacement 506。抓取时刻与榜头日期不同，见原始记录。 |
| SRC-OPENREVIEW | 本窗没有请求暂停的验证入口和具名历史身份，只用现可读作者、arXiv 和刊方原件。 | 未触发 | 具名同版足够出的保独立角色；无可用早原件列 §5。 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/mm15-methods-analysis-insights) | 按 .20566 具名查作者出版和原文。 | 已检查 | 作者后来出版记录、arXiv 当期版本各有日期角色。 |
| 表外：[HPT](https://github.com/liruiw/HPT) | 按 .20537 具名查初次 Git 对象、README 与首次公告正文。 | 已检查 | Git 提交时钟只给内容时序，原文实验证据独立。 |

[来源停止和日期证据](../_sources/daily-20241002/SOURCE_NOTES.md) · [论文版本、去重和排除](../_sources/daily-20241002/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Whisper turbo：转写负载选择较浅 decoder](https://github.com/openai/whisper/releases/tag/v20240930) | 2024-10-01 | 在同 large-v3 家族保留 encoder，decoder 大幅缩浅，部署必须单验转写及翻译。 2 + 1 + 2 = 5 | 深入完成 | 仅报告 |
| [Vertex Dynamic Retrieval GA：调用搜索由服务端选择](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_01_2024) | 2024-10-01 | 从六月计划变成公开服务资格，定义不强制每个请求用 Search 的部署选择。 1 + 1 + 1 = 3 | 已关闭 | 仅报告 |
| [IW-Bench：元素完整与空间关系用不同验收](https://arxiv.org/html/2409.18980v1) | 2024-10-01 | DOM 解析和由节点位置派生的布局序列可让可见界面结构的错误独立于生成字符串分数。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GUIDE：显式指令 token 的注意力偏置](https://arxiv.org/html/2409.19001v1) | 2024-10-01 | 改变选中指令的注意力质量，比追加措辞更直接，但需要单独验收同层副作用。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RAGProbe：按场景造失败触发题](https://arxiv.org/html/2409.19019v1) | 2024-10-01 | 组合子问题所需文档数量和无答案条件可分别验证，而非只随机生成问答。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Elephant：奖励模型分别作为训练反馈和评估者](https://arxiv.org/html/2409.19024v1) | 2024-10-01 | 有不一致、模糊或低区分度的偏好对时，将清洗和 reward consumer 分开才能辨别指标改变。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MIDAS：逐段复制中间层的训练近似](https://arxiv.org/html/2409.19044v1) | 2024-10-01 | 同训练数据下，逐步扩深能使预训练损失近似的模型在受控推理任务上出现不同结果。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#parameter-depth-与-execution-depth-可以分离) · 原中间 block 扩深、运行深度和 checkpoint 条件 |
| [Prune+Reweight：扩散数据量与类别偏差分账](https://arxiv.org/html/2409.19128v1) | 2024-10-01 | 代表点选择改变数据分布，修正类权重可与 coreset 大小分别实验。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ARDT：简单 AR 推理机的表达与样本证据](https://arxiv.org/html/2409.19150v1) | 2024-10-01 | 把自回归外部轨迹作为计算资源时，局部决策树的表达界与单步容量界分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HybridFlow：训练与生成的局部布局和角色控制](https://arxiv.org/html/2409.19256v1) | 2024-10-01 | 将跨角色数据交接与角色内并行拆开，并在同设备池重排权重分片以复用训练字节。 3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-phase-串行到依赖驱动的跨-phase-重排) |
| [Perception Compressor：对齐压缩搜索和总预算](https://arxiv.org/html/2409.19272v1) | 2024-10-01 | 条件相关性代理与双向上下文可改变保留片段，但校准和压缩前向有成本。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FINE：训练共享谱基再生成不同深度的初始化](https://arxiv.org/html/2409.19289v1) | 2024-10-01 | 跨层共享 U/V 与层级中间块分工，可让适配的范围和保存成本独立选择。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [模拟阵列注意力：滚动覆盖与估算边界](https://arxiv.org/html/2409.19315v1) | 2024-10-01 | KV 滑窗可用 gain-cell 的读乘/覆写组织改变传输路径，但器件和数字外设成本先入账。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [简化视图 Transformer 的 benign-overfitting 相界](https://arxiv.org/html/2409.19345v1) | 2024-10-01 | 相同训练集能插值时，测试误差仍依赖模型内可学信号与噪声相对量。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DOTA：零样本和流式分布校正各有来源](https://arxiv.org/html/2409.19375v1) | 2024-10-01 | 测试样本估类别高阶统计与可选人工反馈的采用边界分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [未配对模态分布对齐需要消除保密度变换](https://arxiv.org/html/2409.19422v1) | 2024-10-01 | 即使两模态边缘分布匹配，共享成分仍可能有不同的变换身份。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [冻单模态投影：相关几何是筛选而非配对](https://arxiv.org/html/2409.19425v1) | 2024-10-01 | 保留各自预训练编码器，通过 CKA 筛选、配对数据和分别 MLP 投影改变对比预训练的经济性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多源 SFT：在 meta init 近似候选样本组合](https://arxiv.org/html/2409.19458v1) | 2024-10-01 | 在同一邻域的 projected gradient/Loss 近似可减少重训子集次数，再用实际训练核验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Faro：把资源计划求解成本纳入 SLO 控制](https://arxiv.org/html/2409.19488v1) | 2024-10-01 | 跨 job 配额由共享约束下的近似 latency utility 决定，快测和慢调是两个时钟。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoT-ST：识别轨迹是否帮助语音翻译](https://arxiv.org/html/2409.19510v1) | 2024-10-01 | 直出译文与先产转写再译是不同的上下文/时延协议。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LISA 系视频分割：稀密输入共用对象查询](https://arxiv.org/html/2409.19603v1) | 2024-10-01 | 将少量上下文帧的语言状态与更多帧的局部时序 mask 输入分离。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Online DPO：pair sampler 可以改变精确梯度收敛率](https://arxiv.org/html/2409.19605v1) | 2024-10-01 | 同一 pair loss 下改变抽样与 sigmoid 局部斜率，影响有限可解模型的迭代误差。 3 + 2 + 2 = 7 | 深入完成 | 整合 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#刷新候选不等于已经补齐-coverage) · 已独立复核实际写入 |
| [AM-LoRA：冻结旧支路再学习任务混合](https://arxiv.org/html/2409.19611v1) | 2024-10-01 | 旧 LoRA 的保存与新任务实际调用是两类决策，可让相互干扰可测。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SFD：蒸馏训练成本和部署 NFE 使用同一族比较](https://arxiv.org/html/2409.19681v1) | 2024-10-01 | 在受控蒸馏中，时间端点、teacher solver、学生混合系数和 step 条件是可单独干预的约束。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PEAR：以 copy proxy 拟合固定 head 输出系数](https://arxiv.org/html/2409.19745v1) | 2024-10-01 | 权重可以在校准后静态折叠，但 proxy 选择和任务外失效要单独监测。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ATS：每 token 温度后校准](https://arxiv.org/html/2409.19817v1) | 2024-10-01 | 一个统一温度掩盖 token 处不同置信漂移，保持原 argmax 的校准目标可单验。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RouterDC：同时对比 query/query 与 query/模型](https://arxiv.org/html/2409.19886v1) | 2024-10-01 | 多个模型在同 query 上都能成功时，学习归一化匹配可避免只监督唯一赢家。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ConTestS：换条件接口会改变词 span 的联合估计](https://arxiv.org/html/2409.19984v1) | 2024-10-01 | 固定同一个真正联合分布可以换分解顺序，但两种实际接口估计的条件分布未必一致。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Influence Functions：归因反例要先区分代理](https://arxiv.org/html/2409.19998v1) | 2024-10-01 | 近似 iHVP、是否接近稳定点和参数影响与行为影响的映射是三种独立失败。 3 + 1 + 2 = 6 | 深入完成 | 仅报告 |
| [CPO 翻译质量：对齐优化与评价多口径](https://arxiv.org/html/2409.20059v1) | 2024-10-01 | 以 scorer 选偏好会锚定评价标准，其他词面/神经指标需要独立验证。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MemSim：合成记忆证据外部拥有可追溯约束](https://arxiv.org/html/2409.20163v1) | 2024-10-01 | 先采样结构化关系和事实，再渲染用户消息和答案，可减轻生成测试题的事实漂移。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [提示技巧复测：行为效应随验证协议变化](https://arxiv.org/pdf/2409.20303v1) | 2024-10-01 | 多模型上重测若干原提示效应时，工具必须把任务采样、统计及模型版本分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RRS：用旋转处理 spike，用运行时块尺度处理 channel](https://arxiv.org/html/2409.20361v1) | 2024-10-01 | 将两种 outlier 分开决定近似、权重量化和还原轴。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [QAEncoder：为文档估一个可能的问题分布](https://arxiv.org/html/2409.20434v1) | 2024-10-01 | 扩写问题的向量期望和区分文档身份的指纹有两个检索角色。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Intel SHMEM：在 SYCL kernel 内发设备侧通信](https://arxiv.org/html/2409.20476v1) | 2024-10-01 | GPU aware host API 与 GPU initiated 计算内操作的调用和进度所有权不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FreeMask：选去噪时步和层的跨注意力掩码](https://arxiv.org/html/2409.20500v1) | 2024-10-01 | 掩码语义和清晰度随位置/时点变，不应直接将一次 cross-attention 当稳定对象区域。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HPT：以不同机器人的 stem/head 训练可复用 trunk](https://arxiv.org/html/2409.20537v1) | 2024-10-01 | 对齐视觉/本体输入 token 协议，任务输出和控制条件仍由机器端的 head 拥有。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Repo 代码幻觉：任务上下文依赖与正确性分账](https://arxiv.org/html/2409.20550v1) | 2024-10-01 | 仓内 API 名称和依赖关系引用错误可独立于功能测试诊断。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MM1.5：不同训练阶段的数据决定不同视觉能力](https://arxiv.org/html/2409.20566v1) | 2024-10-01 | 高分辨率文字图像、合成 caption 和 SFT 对 grounding/multi-image 提供的证据应分布保存。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SLM 映射能否保继承文本指令](https://arxiv.org/html/2409.20007v1) | 2024-10-01 | 合成语音文本配对与后训练已有 text LLM 的目标可分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PyPIM v2：共享 tensor view 的搬运验收](https://arxiv.org/html/2308.14007v2) | 2024-10-01 | 新版明确张量切片的存储身份，以及跨 crossbar 时何处物化数据。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [OrchestraLLM v3：不同数据集训练的 SLM／LLM 路由](https://arxiv.org/html/2311.09758v3) | 2024-10-01 | 新增以另一套对话数据训练的 router，同语料／跨语料分工与计算成本一起比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [EILeV v3：跨视频域诊断与开源基线](https://arxiv.org/html/2311.17041v3) | 2024-10-01 | 为已有跨域 narration 加编码分布诊断与两个开放多模态基线，显式保 context 限制。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Code Prompting v3：语义等价格式的跨底座反证](https://arxiv.org/html/2401.10065v3) | 2024-10-01 | 新增 code-only／text-only 底座和扩展逐模型消融，使 code 格式的收益条件可核。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [HiTs v2：层次表示在 margin 与不同树深下的差异](https://arxiv.org/html/2401.11374v2) | 2024-10-01 | 以超曲空间内分层条件配对的额外消融检查原模型。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Rowen v2：不同 retrieval detector 的收集费和误判](https://arxiv.org/html/2402.10612v2) | 2024-10-01 | 由跨语言一致性扩为跨模型一致性及混合门控，并单列 LLM 调用与检索代价。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PEDANTS v2：把题型和规则代理显式拼入判分](https://arxiv.org/html/2402.11161v2) | 2024-10-01 | 新增独立预测规则和题型分布，再与原词面特征共同拟合最终判分。 重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) |
| [AmbigNLG v3：人选澄清条件后的生成评价](https://arxiv.org/html/2402.17717v3) | 2024-10-01 | 将系统提出的澄清条件留给人选择，再检查后续输出与参考的差。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Captain v2：更换组内参与者模型的局部账](https://arxiv.org/html/2405.19425v2) | 2024-10-01 | 保组长时更换内层模型和去掉协作组件，比较质量与代价。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Judging Judges v4：分别拟合一致性与偏好方向](https://arxiv.org/html/2406.07791v4) | 2024-10-01 | 新增双向逐步 AIC 分析，以分层对照区分模型、任务、答案质量差与长度。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [词级概率 v2：空格校正后重新测人类阅读](https://arxiv.org/html/2406.10851v2) | 2024-10-01 | 前置 whitespace 的概率归属可变，但更合实验观察条件不必拟合更好。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [模型编辑崩溃 v2：旧结论的跨底座及位置反例](https://arxiv.org/html/2406.11263v2) | 2024-10-01 | 用额外模型和位置实验校准旧 ROME 分母异常的适用范围。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Generation as Classification v2：模型数与任务适用面](https://arxiv.org/html/2406.12585v2) | 2024-10-01 | 增 MMLU 的组合规模和翻译/摘要对照，检验额外模型成本的适用边界。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [E2CL v2：记录训练损失曲线，保持执行验收分开](https://arxiv.org/html/2409.03256v2) | 2024-10-01 | 增加各阶段 epoch 损失读数，观察给定训练配置下变化并保留独立的动作验收。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DEEM v2：问答格式改变视觉鲁棒评测的可比性](https://arxiv.org/html/2405.15232v2) | 2024-10-01 | 在原 RobustVQA 中用同一基线比较是非与多选格式，暴露选项顺序敏感。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的格式和候选排序边界。 |

## 4. 证据与知识整合

### [Whisper turbo：转写负载选择较浅 decoder](https://github.com/openai/whisper/releases/tag/v20240930)

[精确代码](https://github.com/openai/whisper/blob/v20240930/whisper/__init__.py)公布 checkpoint 别名，GitHub release 09-30T18:21:20Z，PyPI 源包随后，HF 权重 10-01Z 数次上传均在窗。同家族 [作者说明](https://github.com/openai/whisper/discussions/2363) 和 [HF 原 config](https://huggingface.co/openai/whisper-large-v3-turbo/raw/f1baaf0c070f/config.json)支持 large-v3 的 32→4 层与再微调。tag [README](https://github.com/openai/whisper/blob/v20240930/README.md#available-models-and-languages) 的约 8 倍只对 A100 英语转写相对 large 行，官方未披露该技术说明完整 batch、长度及延迟分位数。发布作者在同系列上继续两轮多语转写微调，并结合既有 SDPA patch 报速度，不能纯归因 decoder 层数。FLEURS 与 Common Voice 15 条件不同，泰语和粤语在作者比较里有较大退步；翻译也独立退步。固定 tag 的 CLI 改默认模型，仍需按任务验收。这个版本有实际兼容与目标取舍，模型部署仍需各按任务验收。

### [Vertex Dynamic Retrieval GA：调用搜索由服务端选择](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_01_2024)

官方 10-01 带日期的 release 段实证同一功能在 Vertex API GA 与 Agent Builder GA-with-allowlist。六月原文只预告；更晚 [v1.70.0 schema](https://github.com/googleapis/python-aiplatform/blob/v1.70.0/google/cloud/aiplatform_v1beta1/types/tool.py#L436)带 mode 和 optional threshold，该 Python 包 10-09 上传，仅旁证已经描述的服务控制接口。未证当日精确评分模型、阈值或成本收益，当前保服务事实闭环。

### [IW-Bench：元素完整与空间关系用不同验收](https://arxiv.org/html/2409.18980v1)

New #9。§3.2–3.4 与 §5。1200 对按难度和来源区分，比较单纯字符串、元素和布局，同时计算真实网页与合成网页的处理成本。元素/布局的良好表现不签功能、事件处理或无障碍，只保离线界面输出的评价。

### [GUIDE：显式指令 token 的注意力偏置](https://arxiv.org/html/2409.19001v1)

New #23。§3.1–3.3、Figs.2–5。选择已有指令位置增加 logit bias，校准 Δ 后有长摘要/多指令的局部对照；Influence 是传播量及准确率相关，未校准为可靠的因果或置信度，指定测试和 1M tokens 的 SFT 范围外不作外推。

### [RAGProbe：按场景造失败触发题](https://arxiv.org/html/2409.19019v1)

New #32。§3.1–3.2、§5.1–5.3 Figs.3–5。3 套文档/5 个开源 pipeline 与场景覆盖；跨文档组合的失败率较高衡量测试构造的识别范围，依赖生成题有效性、评分和样本域，不能当生产事故率或证明偏差来源。

### [Elephant：奖励模型分别作为训练反馈和评估者](https://arxiv.org/html/2409.19024v1)

New #35。§3.1–3.3、§4.1–4.3 的模型与原对端用户对照分别读出 PPO、PRO 和重排。CHH-RLHF 修掉明确问题对后仍是有限偏好定义，独立人工评价趋势受模型/域/实验预算，不承诺更强 RM 总改善或将训练 RM 自评分当真值。

### [MIDAS：逐段复制中间层的训练近似](https://arxiv.org/html/2409.19044v1)

New #44。§3.1–3.3、§4.1–4.4、§5 / T1–3、Figs.1–3。Algorithm 1 复制中间 block 的参数构造较深模型，随后分别更新；原文未交代优化器状态如何跨阶段迁移；主要看原 1B/2B/8B UL2 近似预训练指标、带上下文 QA／非上下文与合成原语，FLOPs、时间和准确率不互代。相似激活和 skip 不能证明模型真正用了相同内部程序。

### [Prune+Reweight：扩散数据量与类别偏差分账](https://arxiv.org/html/2409.19128v1)

New #74。§3 剪集与参考扩散损失 DRO 类权重、§4 的 CIFAR-10 DDPM 与 latent 结果。参考模型、样本编码和搜索有前置成本；保一方受控任务上的 FID/迭代目标和样本率，不按 2.34–8.32 倍宣传约束其它原始/监督任务。

### [ARDT：简单 AR 推理机的表达与样本证据](https://arxiv.org/html/2409.19150v1)

New #88。§§3.1–3.4 的 automata/tape/circuit 构造明确树深、状态和可见历史，§4.1–4.3 TinyStories 与借用 Transformer 表征的数学实验接口不同。样本生成评分、词表和生成长度不足以替代大模型系统容量。

### [HybridFlow：训练与生成的局部布局和角色控制](https://arxiv.org/html/2409.19256v1)

New #141，本窗 Tuesday 原榜，卷首投稿日期 09-28 与公开榜不同。§4/F5 由单 controller 发角色调用，actor rollout 的 data future 在调用后返回，由 critic 的 collect/distribute 接跨角色数据布局并按依赖消费，角色内 collective 仍留本地；这不证明所有阶段可无依赖并发。§5.2–5.3/F7–8 在同设备池串行训练/生成，从 micro-DP 局部收集权重并选择 rollout TP 分组，使训练 rank 原有分片处在需要的生成分片中。F8 的具体形状与组成员不可随意搬到其他 TP/PP。T2 的零冗余只指切换时不需另保存训练权重副本，不保证全 HBM 峰值、optimizer、激活和 rollout KV 皆不增加。§8.4/F14–15 的转移/生成耗时绑定模型、GPU 人口和规定的分组。Ch36 已有 layout-compatible phase sharing、重分片和运行条件，无 Books 新段。

### [Perception Compressor：对齐压缩搜索和总预算](https://arxiv.org/html/2409.19272v1)

New #148。§3 核对双向感知、关键短语与迭代压缩，§4 NQ 20 文档等对照测不同压缩率、位置召回和质效。对比 LongLLMLingua 的实际预算/长度受任务与 compressor 接口，不推任意上下文裁剪稳健。

### [FINE：训练共享谱基再生成不同深度的初始化](https://arxiv.org/html/2409.19289v1)

New #154。§3.2–3.3、§4.2–4.3、§5.1 T1。冻结共享基并学习每目标/层系数后再训练目标扩散网络；受测定义是 ImageNet-1K 等若干深度与小子集初始化，计源模型与基生成，不能从矩阵共享推不同数据或推理精度。

### [模拟阵列注意力：滚动覆盖与估算边界](https://arxiv.org/html/2409.19315v1)

New #168。§§3.2–3.6 图2–4，§4.2–4.6 SPICE+layout estimate 对照 GPU attention；只保单元/外设仿真、短窗口与模型适配的分责，数值不当实测芯片或端到端 LLM 服务。

### [简化视图 Transformer 的 benign-overfitting 相界](https://arxiv.org/html/2409.19345v1)

New #180。§3 假定来自结构化两类空间与一层 softmax attention+线性 head，§4 main results 区分样本/信噪比，§6 两组验证限模拟和 MNIST 的作者修改设置。保持证明与实验各自限制，不能给多层预训练网络统一泛化阈值。

### [DOTA：零样本和流式分布校正各有来源](https://arxiv.org/html/2409.19375v1)

New #187。§3.1–3.4、§4.1–4.2 T1–5。流式特征高斯估计与原零样本动态融合，均值/协方差消融和 5%/15% 人工场景分报；到达顺序与标签可得性会改测量，不能以少量标注结果当完全无监督收益。

### [未配对模态分布对齐需要消除保密度变换](https://arxiv.org/html/2409.19422v1)

New #206。§§3–4 Theorems1–3 / Figs.1–3。先设线性混合及共有/私有成分；边缘对齐可辨识依赖去除保分布变换、分布结构或额外结构，条件充分非必要。§6 的受控模拟、域适应实验不授任意未配对模态或确定逐样本匹配。

### [冻单模态投影：相关几何是筛选而非配对](https://arxiv.org/html/2409.19425v1)

New #207。§§2–4 与 §5.1–5.5。CKA 两两比较是代理；同任务 ablation 分 encoder pair、projector 与数据。DINOv2+RoBERTa-Large 的 12 分类、2 检索及训练预算有一方前置模型成本和数据限定，无分类方法普适保证。

### [多源 SFT：在 meta init 近似候选样本组合](https://arxiv.org/html/2409.19458v1)

New #225。§§3.1–3.4 Table 1、§§4.1–4.3 Table 3 / Figs.2–4。先全任务多任务训练取得共同起点，保每样本随机投影梯度，再以局部一次函数估算 fine-tuning loss；5050 随机子集和 10% 邻域小误差是受测，不涵盖大位移、交叉资源或总训时。

### [Faro：把资源计划求解成本纳入 SLO 控制](https://arxiv.org/html/2409.19488v1)

New #242。§§3.1–3.5、§4.1–4.4、§§5–7。将时延 SLO 转成 utility，用分布预测、relax 和可行缩减，跨 job 找容量；实测 Ray Serve/K8s trace replay 与大规模 simulation 分开，冷启动较子秒 SLO 慢，§6.3 的 ResNet18/34 混合负载下，SLO 违反率与损失 utility 分别对比，并无可通用的单一改进倍率。后到 EuroSys 25 是同家族发表。

### [CoT-ST：识别轨迹是否帮助语音翻译](https://arxiv.org/html/2409.19510v1)

New #254。§3.1–3.2、§4.2–4.4 T2–5。作者冻结 speech encoder/LLM，Q-Former 等投影按 ASR、带真转写输入 MMT、连续输出切分；真转写上限与模型转写误差分别披露，CoVoST-2 BLEU 和 MuST-C zero-shot 不能外推低资源/实时。

### [LISA 系视频分割：稀密输入共用对象查询](https://arxiv.org/html/2409.19603v1)

New #302。§§3.1–3.4 Figs.1–2 与 §5.2–5.4，single SEG 作为对象查询交给帧级 mask 解码；视频推理/分割数据与稀密抽样计入。token 复用不保证遮挡恢复、时间身份不混或任意开放场景。

### [Online DPO：pair sampler 可以改变精确梯度收敛率](https://arxiv.org/html/2409.19605v1)

New #303。§§3.2–4.2 Eq.6/Condition1/Theorems1–6。穷举有限回答、表格 softmax、Bradley–Terry、reference init 和指定步长下，均匀是线性；混合按真实奖励（oracle）或当前 margin 补偿才能消去线性项。无偏带噪只保证到尺度且 practical P* 要拒大 margin。真实生成 §5 用 posterior/logit mixing、局部指令奖励 T2/T3，理论不直接授实测效率或安全。

### [AM-LoRA：冻结旧支路再学习任务混合](https://arxiv.org/html/2409.19611v1)

New #308。§3.2–3.5 F2，§4 T1–2。保存旧 LoRA 和 backbone，新任务学习自身支路及 attentional selector，用稀疏约束调选择。评估训练终了各任务均分及参照，小任务族的结果不等任意 task ID 可得、lazy load 或无旧域退化。

### [SFD：蒸馏训练成本和部署 NFE 使用同一族比较](https://arxiv.org/html/2409.19681v1)

New #343。§3.1–3.4 Figs.3–8/T1、§4。CIFAR-10 2NFE FID 基于 50k 固定 latent，假设同 solver/任务；训练墙钟与预测 eval 数不同。Variable-NFE 另比较 step-conditioned 与下个时标，不能以低到 NFE 签跨分布普遍等质量。

### [PEAR：以 copy proxy 拟合固定 head 输出系数](https://arxiv.org/html/2409.19745v1)

New #374。§§3–4 / Fig.2 比较 head proxy 与系数融合，§§5.1–5.2 / Tables 2–4 提供 RAG 对照和运行费用。冻模型优化复制损失，衰减对该代理不利 heads；不可由 copy 向所有检索事实外推，也不可将折叠乘法描述为无需 calibration、checkpoints 验收或所有运行时零费。

### [ATS：每 token 温度后校准](https://arxiv.org/html/2409.19817v1)

New #410。§4–5 / T1、§7；只训练读出 head，每步预测正温度，selective smoothing 与 loss weight 分开。Llama2/Qwen 的 ECE/Brier 对照受任务和 Alpaca GPT-4；TriviaQA 的 Qwen 某对照体现欠置信，判别置信不能替代回答的语义不确定或校准移植。

### [RouterDC：同时对比 query/query 与 query/模型](https://arxiv.org/html/2409.19886v1)

New #445。§3.1–3.5 Figs.1–4、§4 T1–5。encoder 与模型 embedding 更新，候选大模型冻结；使用离线候选正确度/软预测约束，不等跨提供商端到端总费。已测 ID/OOD 口径、低 margin 及失败人口另验。

### [ConTestS：换条件接口会改变词 span 的联合估计](https://arxiv.org/html/2409.19984v1)

New #496。§§4–7 Figs.1–2/T1 与 Limitations。两相邻词/位置、News 和 WikiText-2 的 Wilcoxon 配对检验与少模型规模；Llama2-chat-7b 和 Flan-T5-xl 在 News 两个非显著。AR 采用填空提示/额外条件，不能把其不同概率接口比较当标准单向 next-token chain rule 失效。

### [Influence Functions：归因反例要先区分代理](https://arxiv.org/html/2409.19998v1)

New #505。安全范围只用 §3.2 T3 Grammars/MathQA 类归因、§4.1 F3 模拟、§4.2 F5 中对应良性项和 §4.3 F7–8 的良性分类反例。受控模拟有精确 Hessian 参照，真实模型近似质量不能由同一个判别精度推出。表示相似基线比受测近似在所定义类归因上好，不证明它可因果识别哪些训练样本促成真实行为。

### [CPO 翻译质量：对齐优化与评价多口径](https://arxiv.org/html/2409.20059v1)

New #531。§§3–5 / 实验表；比较同高质量数据的 SFT 与 CPO，分别报告优化内帮助和域外评估漂移。改用 base model 自产候选的受控比较不能等价所有模型/翻译语种，不能从神经指标更好代人审。

### [MemSim：合成记忆证据外部拥有可追溯约束](https://arxiv.org/html/2409.20163v1)

New #579。§§3–5 / Figs.2–4。贝叶斯关系图保持消息事件和证据的来历，作者对比多类 memory 策略及合成 QA 一致性，生活模拟和生成质量不是长期真人隐私、可靠性或一般服务测量。

### [提示技巧复测：行为效应随验证协议变化](https://arxiv.org/pdf/2409.20303v1)

New #639。精确 PDF v1 §§2–4 Figs.1–5。各基准人工双查后取 150 样本，比较单模型单提示与原试验不同模型／题集。选定开放推理评估中多数策略难重复显著效应，个别再读特定 Llama3 有变化。不同原研究的设置并不配平，受控反例限所测协议。

### [RRS：用旋转处理 spike，用运行时块尺度处理 channel](https://arxiv.org/html/2409.20361v1)

New #653。§3.1–3.3 Eq.1–4/F4–5，§4 T1、T4/F6。离线旋权重和 GPTQ，部分 projection 前 online rotation，分组拿 runtime max、不把异常迁移权重，反量化 tile 后还原尺度并归约。增大组降低平滑精度，RTX 4070 Ti 的 NVBench 融合 GEMM（LLaMA-7B shape/seq1024）不可当整服务吞吐或普遍低比特稳定。

### [QAEncoder：为文档估一个可能的问题分布](https://arxiv.org/html/2409.20434v1)

New #687。§3 的 cone 假设、问题生成与向量平均/融合、§4 多 retriever/语言/数据集。生成范围控制相关性，索引更新与生成成本另付。只保离线 dense retrieval 测量，不能从语言平均或命中推 RAG 回答真实。

### [Intel SHMEM：在 SYCL kernel 内发设备侧通信](https://arxiv.org/html/2409.20476v1)

New #702。§3–5 比较 subgroup/workgroup 协作和直接 load/store、copy engine 分支，设备等待和完成语义依传输/拓扑。论文 benchmark in-kernel 通信不能转作训练 all-reduce 端到端、多设备全兼容或同步自行消失，保后端和注册条件。

### [FreeMask：选去噪时步和层的跨注意力掩码](https://arxiv.org/html/2409.20500v1)

New #711。§§4.2–4.3 的 MMC 与融合定义，§§5.2–5.4 的消融和视频编辑对照；空间、时间及 cross-self 模块角色不同，受限原文本视频和编辑任务。无额外微调仍有选 mask、额外推断与质量核验，不能由图像质量自动推出时间一致性。

### [HPT：以不同机器人的 stem/head 训练可复用 trunk](https://arxiv.org/html/2409.20537v1)

New #728。§3/F2/F3 序列、§§4–5 F7–12/T3。[更早时间的 Git 对象](https://github.com/liruiw/HPT/tree/53dbfce)已描述共享 trunk 和使用示例，但未包括这些独立受控数据；本窗只采用 27 套默认与 52 套更大混合、sim/真实任务分报；从头/冻结/微调 trunk 等对照，真实两 embodiment 且少任务/演示，未证任意控制域迁移、节拍或安全。

### [Repo 代码幻觉：任务上下文依赖与正确性分账](https://arxiv.org/html/2409.20550v1)

New #731。仅普通代码生成研究；§§3–5 的六模型人工 taxonomy、上下文和检索对照。真实项目上下文的代理和样本有限，检索降低部分幻觉不能证明修改能编译、正确、安全或覆盖隐含约束。

### [MM1.5：不同训练阶段的数据决定不同视觉能力](https://arxiv.org/html/2409.20566v1)

New #743。§3.1–3.5 Figs.2–4、§§4–6 的模型与 Video/UI 对照。先低分辨率预训练，再高分辨率 OCR/合成 caption 的 CPT，再任务 SFT；动态分图、坐标约定与最大像素增加视觉 token/训练费。报告中 1B–30B 和 dense/MoE 各有指标，不按 best 互换。

### [SLM 映射能否保继承文本指令](https://arxiv.org/html/2409.20007v1)

Cross #804。精确 §§III–V。保原 text LLM 的指令能力，通过自动配对链接 speech encoder；Dynamic-SUPERB 与 AIR-Bench-Chat 特定输出接口，格式/CoT 表象不证明开放语音推理、音色迁移或无合成域偏置。

### [PyPIM v2：共享 tensor view 的搬运验收](https://arxiv.org/html/2308.14007v2)

Replacement #901。[v1](https://arxiv.org/html/2308.14007v1) → exact v2。v1 已有数字 PIM ISA、GPU bit simulator 和 Python 张量编程。v2 §V-A 的 view/对齐分配和 §VI-A/B F13 新分张量 API 的正确性、模拟周期、原理论界及 host driver 吞吐；数组间 reduction/sort 会搬运，正确性在模拟器对 NumPy 验。没有可推广至目标 LLM 的整机带宽与执行证据。

### [OrchestraLLM v3：不同数据集训练的 SLM／LLM 路由](https://arxiv.org/html/2311.09758v3)

Replacement #927。[v2](https://arxiv.org/html/2311.09758v2) → exact v3。v2 已有 SLM/LLM 两种消费者、对比学习和多数投票。v3 §4.5/Table4 新把 MWOZ、SGD 互换 router 训练与验证语料并报告 assignment ratio；少训练来源不证明更大 LLM 的 domain 优势一般成立，表内 compute 与真实 API 价格／尾时延也不同。

### [EILeV v3：跨视频域诊断与开源基线](https://arxiv.org/html/2311.17041v3)

Replacement #930。[v2 §4.3.1 / Fig.5](https://arxiv.org/html/2311.17041v2)已有 Ego4D 训练迁移到 EPIC-KITCHENS-100、示例数及 STS-BE/ROUGE-L 对照。v3 §5.2/Fig.3 新以冻结 BLIP-2 visual encoder 的 t-SNE 比较两套数据，Fig.4 加 Kosmos-2／Otter 对照。模型上下文容量不同，Kosmos-2 最多 2 shot；投影和 narration 相似度分别限制比较，不能将数据域距离当迁移原因或环境事实。

### [Code Prompting v3：语义等价格式的跨底座反证](https://arxiv.org/html/2401.10065v3)

Replacement #959。[v2](https://arxiv.org/html/2401.10065v2) → exact v3。v2 已有代码 prompt 作为结构化呈现。v3 §6 和 App.T9–14 补代码专用与文本模型，保 Mistral／Mixtral 的条件和 BGQA-1 反侧，不把代码 token 全当推理语义，也不由格式生成分数推编码执行正确。

### [HiTs v2：层次表示在 margin 与不同树深下的差异](https://arxiv.org/html/2401.11374v2)

Replacement #963。[v1](https://arxiv.org/html/2401.11374v1) → exact v2。v1 已有以曲率和损失组织层级。v2 App.C T6 增两个 loss margin 取值与 F-score 对照，§附录的其他数据保学科范围，只采通用 WordNet，条件限原派生 hierarchy，不能从短距离推自动恢复所有类别树。

### [Rowen v2：不同 retrieval detector 的收集费和误判](https://arxiv.org/html/2402.10612v2)

Replacement #987。[v1](https://arxiv.org/html/2402.10612v1) → exact v2。v1 已以跨语一致性控制是否检索。v1 已有检索数和其他 detector 的主对照；v2 §3.2.3–3.2.4 加跨模型与组合一致性，§5.1–5.5 Tables 2–5 增 NQ/TriviaQA 与单列 LLM 调用，阈值、检索频次和质量需成对。跨语一致不代表事实，参照检索次数也未计算服务价格／尾时延。

### [PEDANTS v2：把题型和规则代理显式拼入判分](https://arxiv.org/html/2402.11161v2)

Replacement #988。[v1](https://arxiv.org/html/2402.11161v1) §4 用一个 logistic 读 TF‑IDF 与 token 匹配量；v2 §4.1/Definitions 1–2 又以两支独立 logistic 各预测七类规则／题型的概率向量，并与原 TF‑IDF 和 token 特征拼接给最终二分类器。这是把可能的适用人评规则显式代理化，规则／题型训练分类仍依作者层级。§5.2 的判分反例按题型与文字重合分析，提示有参考答案的判断仍与输出人口和参照质量有关；跨版本不同样本不能隔离两支对性能的因果贡献。Ch66 已覆盖带约束的参照和指标代理，保版本事实，未改书。

### [AmbigNLG v3：人选澄清条件后的生成评价](https://arxiv.org/html/2402.17717v3)

Replacement #995。[v2 §5/T4–5](https://arxiv.org/html/2402.17717v2)已有 zero-shot 普遍报歧义、类别与候选补写。v3 §§6.1–6.4/Fig.6 新在 100 条题的 2,140 个 GPT-3.5 提示选项中由标注员择合适补句，读 ROUGE-L 和 BERTScore。参考文本目标和模拟流程不把注解员变成在役客户，也不由分数授予真实意图识别或自动提交。

### [Captain v2：更换组内参与者模型的局部账](https://arxiv.org/html/2405.19425v2)

Replacement #1077。[v1](https://arxiv.org/html/2405.19425v1) → exact v2。v1 已有动态组建团队。v2 §3.4 T6–7 给普通 HumanEval/MATH 子集与弱参与者 comparison，成本受 17/25 小样本和 manager 后端，科学应用舍去。不证明开放自治或权限正确。

### [Judging Judges v4：分别拟合一致性与偏好方向](https://arxiv.org/html/2406.07791v4)

Replacement #1090。[v3](https://arxiv.org/html/2406.07791v3) → exact v4。v3 已有交换位置、重复一致、公平性与长度相关。v4 §3.1–3.2、§4/Fig.4、App.F.1 T3–8 新分基准拟合并分 PC/PF，观察 judge/candidate 身份、任务等。变量选择只是回归证据，保弱长度关联、不同标签接口和有限基准，不从交换稳定推出正确或公平。

### [词级概率 v2：空格校正后重新测人类阅读](https://arxiv.org/html/2406.10851v2)

Replacement #1102。[v1](https://arxiv.org/html/2406.10851v1) → exact v2。v1 已有让词前空格归后空格的 decoding 构造。v2 §4 实增 Pythia 训练阶段与自然阅读时间（F3–4），若干切片校正使拟合变差；garden-path、自然阅读和正确词联合概率是三种评价，不能用相关性反证 token 语义的数学条件。


### [模型编辑崩溃 v2：旧结论的跨底座及位置反例](https://arxiv.org/html/2406.11263v2)

Replacement #1106。[v1 §§4–5](https://arxiv.org/html/2406.11263v1)已讨论 GPT-2-XL、GPT-J 的分母异常及实现区别。v2 §4/Fig.3 及 App.A.3–5/Figs.7–8/Tables 6–7 增参考底座变化和位置条件对照，含 Mistral-7B / Llama3-8B 的不同表现。变化限于作者条件；合成修改、编辑任务质量和通用稳定性分别评价，不凭该实验证明 ROME 全部架构的失效因果。

### [Generation as Classification v2：模型数与任务适用面](https://arxiv.org/html/2406.12585v2)

Replacement #1113。[v1 Tables 5–6](https://arxiv.org/html/2406.12585v1)已含 MMLU 和 MT-Bench 的 thresholded 组合；v2 §§4.3–4.4/Table 3 增同族组合规模、App. Table 11 增翻译/摘要。BLEU/chrF/ROUGE 只在作者模型和任务成立；共享回退和调用模型数影响实际费用，ensemble token 占比不可直接当墙钟节约。

### [E2CL v2：记录训练损失曲线，保持执行验收分开](https://arxiv.org/html/2409.03256v2)

Replacement #1206。[09-07 的 v1](../../09/07/README.md#e2cl用环境反馈训练行动纠错)及 [v1 App.C Fig.8](https://arxiv.org/html/2409.03256v1)均已有训练机制、VirtualHome 操作和逐长度可执行对照。只采用 v2 App.C.3/Table 5 的 BC、NAT 与该方法逐 epoch 原损失轨迹；三种目标/样本的损失不能互相认证优化速度、真实运行时间或任务成功。

### [DEEM v2：问答格式改变视觉鲁棒评测的可比性](https://arxiv.org/html/2405.15232v2)

[原榜 R1065](https://web.archive.org/web/20241001193459id_/https://arxiv.org/list/cs/new#item1065)。[同家族 v1](https://arxiv.org/html/2405.15232v1)已有扩散辅助目标、RobustVQA 和主要效果。v2 §4.1 Table 5 用同一 MM-Interleaved 基线在 RobustVQA-A/R/V 三个基于 ImageNet-A/R/V2 的数据切片比较两种提问格式，多选会随选项顺序变化。换题面也改变接口，所以不以差值证明只有顺序引起成绩变化。评估仍限所测模型、数据和提示。原榜的文本重合被定点比对为另一篇被引用基线，差分不作模型方法的独立重复证据。


## 5. 缺口与下一步

本窗终态保留项见 §2 与[来源侧记](../_sources/daily-20241002/SOURCE_NOTES.md)。机构当期研究目录须取得目标日可读原站目录、带日期公告或同身份技术正文才定点重开。已有 release、模型卡和当日 arXiv 正证的角色单独保持。腾讯混元整源继续按用户停点，需用户解除才重开。已停止身份的 OpenReview 入口不请求。原件缺口不用于正面证据、Books 和无遗漏断言。

DevDay 目前叠有不同角色。可证的旧金山实际发布与官方员工公开消息在北京时间 10-02，交该日窗口。10-01 当日原网页是否更早独立公开仍受当前 RSS 与同期事件时钟冲突，只有 16:00Z 前带真实时间的可读四个原件、未经后来编辑的官方公开记录或可说明原时钟的原始发行制品能改判。此保留不把活动发布提前。已证的 10-02 事件见[后窗正本](../03/README.md#4-证据与知识整合)，Whisper 版本不依赖这两个时钟。

## 6. 复核

复核者：/root/week_acceptance（独立终审），/root（首批校准与 Online DPO 实际 Books 写后）。

结论：通过

对照原 Tuesday 公告的 1,342 个唯一身份与相邻日公告、DataCite 上界、14 个每日来源和实际具名追踪。实际复核正表全部 55 家族与证据配对，包括 New 37、Cross 1、Replacement 15、机构 2。读精确稿的相关实验证据或数学限界，对修订检查前后实质差分。核实 Seed 指定 locale 恢复的论文 47/52、博客 2/31 保留未覆盖条目，并将 HybridFlow 的原榜与较晚的目录元字段分开。PEDANTS 前后两级分类器、DEEM 两种问答格式和同一 evaluator 边界分别复验。

复核时移除 SamPO v3 和 Recall Fan v2 的重复；EILeV、AmbigNLG、ROME/GaC、Rowen、E2CL 改成各自真新增的结果。校正 MIDAS 参数复制，按原件加深 Whisper 的模型/SDPA 同时变化、受限多语和翻译反侧，加深 Influence Functions 的良性归因反例。检查榜上 21 个版本标记的身份和适用范围，定点读相关重合、撤回、纠错与安全条件；抽检题域、方法组合及版本窄改的具名排除，不把宽榜逐项都称为全文读过。外部保留均隔离，当前可执行工作已完成。

研发证据未执行训练或在线基准。V3 与所有相对路径及锚点、Git 工作区和暂存区空白检查通过。

非作者 `/root` 已运行首批准入与代表排除校准，并核 Ch34 写前和实际写后。[Ch34 实际段](../../../../books/part-04-training-system/34-dpo.md#刷新候选不等于已经补齐-coverage)在 Coverage 末段与「支持不足时」之间仅新增一段，source-family `SF-2024-ARXIV-2409-19605` 唯一。保存前 SHA `6210ec774bae…`，实盘 `472a97c7947e…`，index `4dd2a590e9640ca0158a19149c313b2d8a1a4d17`，保持两侧段和原索引。非作者实际对照 Condition1/Eq.6/Theorems1–6，保精确与经验带噪证明不同。既有写前、写后结论在本次报告复用。
