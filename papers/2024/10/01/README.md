# Daily Research — 2024-10-01

**规范：** V3
**窗口：** 2024-09-30 ～ 2024-09-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:14:06+08:00

## 1. 结论

复盘 09-30 北京时间的 arXiv 官方列表，周一榜包含 365 个 New、60 个 Cross、265 个 Replacement。初筛了约定主题及有明确线索的类外条目，另按实际公开角色处理机构技术说明和具名工件。经贡献筛选有 51 个材料家族，10 项深入、38 项标准、3 项关闭。整份日期窗待非作者复核。

**写入两处 Books。** TensorSocket 将独立训练实验共享已物化批次的确收、对象生命周期和迟到参与者进度写入 Ch27。视觉状态空间模型的剪枝对照将删输入写入与保留扫描原间距分开，补入 Ch22。TokenCache 和余弦有限状态有既有 owner；本日保留其局部对照。其余不把受限实验或平台发布升级成既定架构。目录缺口和日期归属见 §2、§5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[09-30 Research 快照](https://web.archive.org/web/20240930151446id_/https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml) 09-26→10-01、[API log](https://developers.openai.com/api/docs/changelog) 窗口前后。 | 受阻 | 有公开新闻和版本记录，Research 历史首页不能闭合当日研究目录。09-30 财务文章以商业案例为主，10-01 DevDay 转相邻日。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、窗内北京时间 09-30 02:55 的 [News 可读快照](https://web.archive.org/web/20240929185514id_/https://www.anthropic.com/news)、[API Changelog](https://platform.claude.com/docs/en/release-notes/overview)。 | 受阻 | 历史新闻入口止 09-19 的 Contextual Retrieval；缺当日后段和专门 Research 日期目录，版本日志的有限位置另记录。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/) 09-26→10-09、[2024 Google Research](https://research.google/pubs/?category=2024)、[Vertex AI 日期日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 的 09-30 Preview 路径。 | 受阻 | Technical p4/Cloud 日期切片已读；缺 Google Research 全历史切片，已知 OpenReview 人机验证停止保留。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[AI News p10](https://ai.meta.com/blog/?page=10) 09-24→09-30、[p9](https://ai.meta.com/blog/?page=9) 后续、[工程 09 月](https://engineering.fb.com/2024/09/)、具名 DTC 作者公告/数据说明。 | 受阻 | 当期 FAIR 目录只找到后来回放；实物数据独立定点候选成立，未将整个 FAIR 记作全档。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/)、[p6](https://qwenlm.github.io/page/6/) 的 Qwen2.5 日期段、[VL 72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main) 与 [AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main) 定点历史。 | 已检查 | 可定位的发布目录与相关工件切片未见独立本日事件。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[官方版本日志](https://api-docs.deepseek.com/updates/) 09-05→12-10、[V2.5 主支八项](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)。 | 已检查 | 可检日期面无当日新版本或独立技术说明。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[官方日期日志](https://platform.kimi.com/blog/posts/changelog) 08-28→09-30 和 [MoonshotAI](https://github.com/orgs/MoonshotAI/repositories)，定位 09-30 联网搜索。 | 受阻 | 当日变更正文保留，未恢复此次工具调用的当期说明；[历史路由](https://web.archive.org/web/20241001230108id_/https://platform.moonshot.cn/docs/guide/use-web-search) 只有后窗 HTML 壳，页面 chunk 没有快照。 |
| SRC-TENCENT-HUNYUAN | 用户明确停止整源及已识别同身份。 | 受阻 | 只有用户明确解除相应停止、原入口恢复后才定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首屏与 [p2](https://www.zhipuai.cn/zh/research?page=2)、[官方发布说明](https://docs.z.ai/release-notes/new-released)、CogVideo 与 GLM 日级限窗 Git。 | 受阻 | CogVideo 两个首开、一个合并及 3 个提交见附录；智谱历史研究目录没有同日切片。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)、2024 年论文／技术博客 AJAX 各四页、[组织仓](https://github.com/orgs/ByteDance-Seed/repositories)。 | 受阻 | 论文实际回出 19/18/10/0，博客 2/0/0/0；接口报 52 与 31，不将其余未知身份计零。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆历史版本](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE/releases) 的本日 commit。 | 受阻 | 技术博客历史快照最早近 2025-06；千帆与限日 Git 已查，缺同日技术档。 |
| SRC-XIAOMI-MIMO | [项目站](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo) 与 [MiMo v1](https://arxiv.org/abs/2505.07608v1) 的最初历史。 | 不适用 | MiMo 项目在 2025 年才存在。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Tech Blog](https://agent.minimax.io/docs/techblog) 和双语公开 news API 各 p8→p10。 | 受阻 | 现端最早 EN 2025-02、CN 2024-10-23；没有当窗原始刊物，未以近期博客代替。 |
| SRC-ARXIV | [早旧榜](https://web.archive.org/web/20240930034433id_/https://arxiv.org/list/cs/new)、[本窗周一原榜](https://web.archive.org/web/20240930041433id_/https://arxiv.org/list/cs/new)、[窗末](https://web.archive.org/web/20240930155007id_/https://arxiv.org/list/cs/new)，主题按 12 个约定 cs 子类和上游限关键词补检。[834 条注册](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-29T16%3A00%3A00Z+TO+2024-09-30T16%3A00%3A00Z%7D&page%5Bsize%5D=100) 与日榜的身份关联见附录。 | 已检查 | 同日广榜只作有界查漏，注册不是公开时刻。明确无正文的个别早稿仅按 §5 处置。 |
| 表外：[Diffusers](https://github.com/huggingface/diffusers) | CogVideo #383 指向的 [#9543](https://github.com/huggingface/diffusers/pull/9543) 精确补丁、CogVideo 早期依赖和 Diffusers v0.30.3/v0.31.0 文件。 | 已检查 | 定点核函数兼容与 tag 存在性；仅静态分析。 |
| 表外：[NVIDIA NVLM](https://research.nvidia.com/labs/adlr/NVLM-1/) | 仅追踪当日冒出的 [D-72B 权重历史](https://huggingface.co/api/models/nvidia/NVLM-D-72B/commits/main) 与早项目报告/论文源。 | 已检查 | 精确 UTC 落北京 10-01，移交 10-02；同家族先前公开材料不二评。 |

[查询、榜单锚点、日期与排除收据](../_sources/daily-20241001/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Reality Labs Digital Twin Catalog](https://ai.meta.com/blog/digital-twin-catalog-3d-reconstruction-shopify-reality-labs-research/) | 2024-09-30 | 同日常物件的 3D 参考与部分真实 2D 捕捉有可定位配对。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 数据采集人口和子集许可 |
| [Kimi 开放平台 09-30 联网搜索发布](https://platform.kimi.com/blog/posts/changelog) | 2024-09-30 | 日期日志新增联网搜索功能，保公开接口角色。1 + 1 + 1 = 3 | 已关闭 | 仅报告 · 当期公开功能边界 |
| [Vertex AI Studio prompt templates Preview](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 2024-09-30 | 公开试验入口可对不同 prompt 输入做模板化测试。1 + 1 + 1 = 3 | 已关闭 | 仅报告 · 控制台预览期边界 |
| [CogVideoX #383：LoRA 验证辅助函数兼容](https://github.com/zai-org/CogVideo/pull/383) | 2024-09-30 | 验证代码切换依赖辅助接口，已核首发 patch。1 + 2 + 1 = 4 | 已关闭 | 仅报告 · 具名未合并工件的调用兼容 |
| [MMMT-IF：多轮多模态格式遵守](https://arxiv.org/html/2409.18216v1) | 2024-09-30 | 区分错答与跨轮格式约束失效。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定跨轮格式，本地评估规则不推答案质量 |
| [Flat’n’Fold：人机衣物示范的动作对齐](https://arxiv.org/html/2409.18297v1) | 2024-09-30 | 同样衣物任务中将人示范与遥操作数据分开留身份。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 动作和传感字段的绑台架证据 |
| [Embodied-RAG：语义空间记忆](https://arxiv.org/html/2409.18313v1) | 2024-09-30 | 按地点层次持久保存语义，再向导航或询答供检索上下文。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · Ch26 已有表示、记忆与动作提交分责 |
| [GEMM 输入分布与功耗](https://arxiv.org/html/2409.18324v1) | 2024-09-30 | 固定张量形状及计算 API 时，输入分布仍改变算子功耗。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保单算子条件，不由其写整机能耗规则 |
| [DMC-VB：干扰、专家数据与表征](https://arxiv.org/html/2409.18330v1) | 2024-09-30 | 在同动力学条件下拆视觉干扰、表征目标与示范覆盖。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受控模拟评测的反例与少样本条件 |
| [iWalker：视觉规划与低层控制](https://arxiv.org/html/2409.18361v1) | 2024-09-30 | 把语言驱动步骤同导航/低层控制分层再核实可达性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · Ch26 现有多层动作接口 |
| [CurricuLLM：课程、奖励提议与训练](https://arxiv.org/html/2409.18382v1) | 2024-09-30 | 生成 RL 任务课程及奖励草案并把消化成本留给模拟训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限环境课程设计和少量真机佐证 |
| [生成式检索的多等级相关约束](https://arxiv.org/html/2409.18409v1) | 2024-09-30 | 生成 docid 时把二元匹配改成分级相关约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 已标分级监督的检索接口 |
| [Easy2Hard-Bench：按难度分层](https://arxiv.org/html/2409.18433v1) | 2024-09-30 | 评测按外部难度或同人口估计难度分层而非只读平均。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保题库与作答人口依赖 |
| [TokenCache：选择性复用去噪特征](https://arxiv.org/html/2409.18523v1) | 2024-09-30 | 对冻结 DiT 学习何处重算并分别调 token、block 和 timestep 预算。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 · `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 位移预算、token refresh 和训练 mask](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态) |
| [Align²LLaVA：先人偏好再模型数据选择](https://arxiv.org/html/2409.18541v1) | 2024-09-30 | 将图文匹配偏好筛选同目标模型的样本选择分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 目标模型和主观偏好绑定 |
| [混合信号加速器的层间激活去噪](https://arxiv.org/html/2409.18553v1) | 2024-09-30 | 区分模拟数值噪声和实际模拟硬件老化的校正证据。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 仅按假定噪声模型的受测 CNN |
| [UniKD：统一表征与输出蒸馏](https://arxiv.org/html/2409.18565v1) | 2024-09-30 | 把中间表征变成可与输出分布一起比较的测量对象。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 局部监督目标和师生模型配置绑定 |
| [ODiMO：训练感知异构加速器映射](https://arxiv.org/html/2409.18566v1) | 2024-09-30 | 训练中改变通道映射以适应非同质硬件的算子和格式。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 只保已测 SoC 通道映射 |
| [用检索证据约束澄清问题](https://arxiv.org/html/2409.18575v1) | 2024-09-30 | 通过删去分面证据检验澄清问题是否实际依赖检索。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · gold facet 检索权限和上线查全率分开 |
| [用序列模型估计有假设的动作干预](https://arxiv.org/html/2409.18581v1) | 2024-09-30 | 基于给定因果图的变量序列编码容纳多步动作。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 合成 DAG 和具有可观测假设的任务 |
| [SweetSpan：跨模型 span 选择](https://arxiv.org/html/2409.18583v1) | 2024-09-30 | 在完整候选与跨 tokenizer 逐 token 融合之间，以生成 span 为协作单位。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 跨度协作成本依模型组合及 tokenizer |
| [多方对话的接收者和响应评估](https://arxiv.org/html/2409.18602v1) | 2024-09-30 | 区分受话人识别的结构证据与实际应答选择。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 对话结构信息的受限评测 |
| [从不同解码策略生成摘要偏好](https://arxiv.org/html/2409.18618v1) | 2024-09-30 | 把同一摘要模型的确定性与随机生成候选构造成偏好对。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 摘要对照人口及偏好代理绑定 |
| [编程错误生成提示的阴性结果](https://arxiv.org/html/2409.18661v1) | 2024-09-30 | 语言化错误提示在实际初学者实验中未稳定改进可测行动。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 教学任务样本中的阴性证据 |
| [持续学习的实测增量能耗](https://arxiv.org/html/2409.18664v1) | 2024-09-30 | 持续视觉训练中资源开销须实际量，不能以可训练参数替代。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 训练段与电源读数绑场景 |
| [多音频的相对关系与评测](https://arxiv.org/html/2409.18680v1) | 2024-09-30 | 单音频能力不授多输入分辨、排序与跨音频比较。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 音频配对协议依模型与报告数据 |
| [离散机器人动作码本](https://arxiv.org/html/2409.18707v1) | 2024-09-30 | 动作码本将多模态选择同连续轨迹解码分离。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 所测轨迹码、机器人和动作集合 |
| [SearchDet：长尾开放词汇检测](https://arxiv.org/html/2409.18733v1) | 2024-09-30 | 外部正负参考共同界定开放词汇长尾视觉概念。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 依检索人口和相似候选的检测实例 |
| [顺序决策时限制分配的可行域](https://arxiv.org/html/2409.18735v1) | 2024-09-30 | 序列生成时用可行区间约束每步资源分配。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限连续线性可行域 |
| [MemFusionMap：几何重叠与在线地图](https://arxiv.org/html/2409.18737v1) | 2024-09-30 | 几何可重叠性与长时实例记忆分开给在线地图融合。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 地图标注和位姿假设依数据 |
| [Cottention：余弦注意力和递推状态](https://arxiv.org/html/2409.18747v1) | 2024-09-30 | 余弦核的因果前缀可用固定尺寸累积量交换上下文工作集。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 · `MODEL-SELF-ATTENTION` [Ch14 特征重排与有限状态](../../../../books/part-02-model/14-self-attention.md) |
| [TensorSocket：独立训练共用供数](https://arxiv.org/html/2409.18749v1) | 2024-09-30 | 在共址相近训练间复用已物化 batch，并区分发送、对齐与回收。3 + 3 + 2 = 8 | 深入完成 | 整合 · `TRAIN-DATA` [Ch27 Streaming 与随机性](../../../../books/part-04-training-system/27-data.md#streaming-与随机性) |
| [图表生成的 VQA 问答评审](https://arxiv.org/html/2409.18764v1) | 2024-09-30 | 用对图表内容的问答可压缩部分人工检查但识别盲点依评审模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 依图表题库和问答评审误差 |
| [SoKD：面向学生的教师特征](https://arxiv.org/html/2409.18785v1) | 2024-09-30 | 按 student 可消费性选择 teacher 表征增强。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 增广效应依师生架构，保有限测量 |
| [Open-Nav：给定位候选再选择](https://arxiv.org/html/2409.18794v1) | 2024-09-30 | 路径点候选及语义理由与实际执行层分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 受限候选、开源骨干和真机环境 |
| [MiniVLN：分阶段蒸馏导航](https://arxiv.org/html/2409.18800v1) | 2024-09-30 | 导航压缩分预训练细粒几何表征和下游策略模仿。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 特定 teacher/student 的导航蒸馏 |
| [ARLBench：环境子集和 HPO 排名](https://arxiv.org/html/2409.18827v1) | 2024-09-30 | 基准子集按多种超参配置的秩相关选择，快代理可量化偏离。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保环境子集间的秩相关和外推限制 |
| [IDGen：评测试题的判别力选择](https://arxiv.org/html/2409.18892v1) | 2024-09-30 | 题目合成后须按不同答题者表现判别力再筛。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保题目效用对已知答题者分组的依赖 |
| [Ruler：可复测的长度控制](https://arxiv.org/html/2409.18943v1) | 2024-09-30 | 将长度目标作为可单测的生成约束，区分精确命中与区间容忍。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保语言/tokenizer 与长度规则对应 |
| [PDFed：生成训练的质量与记忆代理](https://arxiv.org/html/2409.18245v1) | 2024-09-30 | 把训练样本记忆检查与联邦交换的质量门分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 经验代理与独立隐私保证分开 |
| [Decoder Inversion：免梯度反演的条件](https://arxiv.org/pdf/2409.18442v1) | 2024-09-30 | VAE 解码器反演可用潜空间自一致残差免除 decoder 梯度。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 有限反演条件属于已知生成编解码接口实例 |
| [流形条件下的高维扩散收敛](https://arxiv.org/html/2409.18804v1) | 2024-09-30 | 理论样本速率对内在维度与 ambient 维度分别结账。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 理论人群假设与估计风险，不作部署改造 |
| [Vision SSM：视觉剪枝保留原扫描间隔](https://arxiv.org/html/2409.18962v1) | 2024-09-30 | 剪掉视觉 token 的输入写入，保留扫描中原间距的状态转移。2 + 3 + 2 = 7 | 深入完成 | 整合 · `MODEL-LONG-CONTEXT` [Ch22 从固定动力学走向选择性与耦合](../../../../books/part-02-model/22-long-context.md#从固定动力学走向选择性与耦合) |
| [扩散收敛率随维度与步数的条件](https://arxiv.org/html/2409.18959v1) | 2024-09-30 | SDE 采样的离散误差与 score 估计误差分开界定。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 条件化理论速率，不作通用实现宣称 |
| [PhysGen：先刚体模拟再视频细化](https://arxiv.org/html/2409.18964v1) | 2024-09-30 | 把显式刚体模拟与视频先验的像素修复串成可分别评估的两阶段。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限二维轨迹和图像修复，适用范围依刚体与视角 |
| [FaithScore: Fine-grained Evaluations of Hallucinations in Large Vision-Language Models v2](https://arxiv.org/html/2311.01477v2) | 2024-09-30 | 在旧原子事实度量上再检查另一个视觉指令数据人口。重要修订，不重复评分 | 深入完成 | 仅报告 · 同族本次证据差额 |
| [PromptKD: Distilling Student-Friendly Knowledge for Generative Language Models via Prompt Tuning v3](https://arxiv.org/html/2402.12842v3) | 2024-09-30 | 在相同教师指导机制下改用另一种 PEFT，比较部署前的适配预算。重要修订，不重复评分 | 深入完成 | 仅报告 · 同族本次证据差额 |
| [Think Twice Before Trusting: Self-Detection for Large Language Models through Comprehensive Answer Reflection v3](https://arxiv.org/html/2403.09972v3) | 2024-09-30 | 黑盒自我反思置信加入开放答案和新基线对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 同族本次证据差额 |
| [CausalBench: A Comprehensive Benchmark for Causal Learning Capability of LLMs v2](https://arxiv.org/html/2404.06349v2) | 2024-09-30 | 给定名称的因果图构造再与有观测数据的提示分账。重要修订，不重复评分 | 深入完成 | 仅报告 · 同族本次证据差额 |
| [RoLoRA: Fine-tuning Rotated Outlier-free LLMs for Effective Weight-Activation Quantization v2](https://arxiv.org/html/2407.08044v2) | 2024-09-30 | 同一旋转感知微调框架对 DoRA 的兼容和实际微调代价。重要修订，不重复评分 | 深入完成 | 仅报告 · 同族本次证据差额 |
| [Fishing for Magikarp: Automatically Detecting Under-trained Tokens in Large Language Models v2](https://arxiv.org/pdf/2405.05417v2) | 2024-09-30 | token 欠训练检测增加代理敏感性横向比较。重要修订，不重复评分 | 深入完成 | 仅报告 · 同族本次证据差额 |

## 4. 证据与知识整合

### [Meta Reality Labs Digital Twin Catalog](https://ai.meta.com/blog/digital-twin-catalog-3d-reconstruction-shopify-reality-labs-research/)

作者 09-30 公告与 [Project Aria 数据入口](https://www.projectaria.com/datasets/dtc/) 共同支持 2,400+ 个现实日常物件的几何和材质数据，DSLR / Aria 输入配对应注明只对一部分物件。几何精度是当期作者的制作口径。未来的 Shopify 7,000+ 是预告；后到 [2504.08541v1](https://arxiv.org/abs/2504.08541v1) 的 2,000 个与协议另算，不反用其覆盖当期。未见本日发布的匹配重建基线或普适效果。

### [Kimi 开放平台 09-30 联网搜索发布](https://platform.kimi.com/blog/posts/changelog)

官方日志将上线联网搜索、文件平台界面和文档变化列在 09-30。可证平台事件；后到网页历史壳能辨页面身份，未恢复当期具体工具消息、服务约束或搜索检索实现。当前文档不回填历史条件。

### [Vertex AI Studio prompt templates Preview](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)

09-30 官方版本日志写明以不同的输入数据集合测试 prompt 格式。支持存在控制台 Preview，不授 API、自动实验重放或模型质量。当前指南已迁移至新产品表述，别回填 2024 的细节。

### [CogVideoX #383：LoRA 验证辅助函数兼容](https://github.com/zai-org/CogVideo/pull/383)

公开 PR 在 09-30T12:49:40Z；首个可核 [a59ed84 精确 patch](https://github.com/zai-org/CogVideo/commit/a59ed84b52c77b88231745cf194ddd216df50560.patch) 仅改 T2V LoRA 验证清理调用，依赖 [Diffusers #9543](https://github.com/huggingface/diffusers/pull/9543.patch) 新增零参数 free_memory 的接口。旧函数只删除循环里的局部绑定，新函数做垃圾回收及清空可用设备闲置缓存；活着的对象引用和 CUDA 已用内存不由此释放。发布 tag v0.30.3 与 v0.31.0 的函数存在性分开，未运行训练；10-01T09:02:53Z 合并另属后窗。

### [MMMT-IF：多轮多模态格式遵守](https://arxiv.org/html/2409.18216v1)

§§2.1–2.3、3.1–3.2、5 与 Figs4–6 给 990 轮带视觉问答逐步添加最多六条全局格式规则。PIF 检查截至当轮所有可程序判定的形式约束，PIF-N-K 再分离指令距离与指令量的比较。相同模型评审存在偏向，故格式检查和答案正确须各自记；较晚保留的对话人口、过滤规则和闭源端点变化限制跨模型推断。

### [Flat’n’Fold：人机衣物示范的动作对齐](https://arxiv.org/html/2409.18297v1)

§III-C/III-D Table II 与 §IV 记录 20 人、44 件衣物、1,212 人/887 机示范，最近时间匹配 ROS2 视觉与动作。手部 tracker 加实测抓点偏移，机器人用末端 gripper 偏移，两路 action schema 不能视同；动作抽象限制手指弯折，折叠/铺平阶段与初态分布影响结果。本文为受控台架的对齐与示范设计，不证跨机器人直接迁移。

### [Embodied-RAG：语义空间记忆](https://arxiv.org/html/2409.18313v1)

§III–IV 和 Fig2 是空间节点与语言描述的 semantic forest，从窄对象或地点到整体场景逐层聚合，查询后恢复相关地点与描述，再由各平台的导航模块执行。19 种环境、逾 200 次评测绑定环境和任务，不把语义召回当定位真值、长期地图同步、常规控制准确性；Ch26 已分开表征与闭环提交。

### [GEMM 输入分布与功耗](https://arxiv.org/html/2409.18324v1)

§§2–4 限同一云 GPU 实例、测量稳定段及 GEMM 配置，输入数值、数值表示和非零比例等影响量级。最高变化接近 40% 是受测设置的核功率观察，实例变化本身约 10W；吞吐、单请求耗能、整机与运营环境要另量。本窗只保留机房供电测量边界。

### [DMC-VB：干扰、专家数据与表征](https://arxiv.org/html/2409.18330v1)

§§3.1–3.2、4.2、5.1–5.3 Figs3–6 用训练分布未见的动态干扰做每评估点 30 回合测试。完整示范下不做 encoder 预训的 NULL+BC 往往是强基线，部分控制状态可重建性与表现相关；仅 1% 专家轨迹时用混合数据预训练另有收益。作者图报训练中最佳在线分数，不能推出部署鲁棒或普遍不需预训练。

### [iWalker：视觉规划与低层控制](https://arxiv.org/html/2409.18361v1)

§III 方法与 §IV–V 区分视觉候选的高层动作规划和固定动作控制器，层间调用消费可执行局部目标。实体行走场景为所选场地、传感器与动作集合，小样本对照没有拆基座常识、低层稳定性及可达性；Ch26 已把策略候选与环境提交分开。

### [CurricuLLM：课程、奖励提议与训练](https://arxiv.org/html/2409.18382v1)

§§III–V、Fig2 与实验表把 LLM 提议子任务和奖励、筛选可运行性、再以已有 policy/预训练初始化分别处理。Gymnasium/Isaac Lab 给对照；§V-B.2 与 Fig8 另有单台 Berkeley Humanoid 限制条件下的步行命令跟踪，与仿真训练及作者附加的稳定性奖励分账。实验不证通用真实机器人课程或消除仿真成本。

### [生成式检索的多等级相关约束](https://arxiv.org/html/2409.18409v1)

§§4.1–4.3、5 与 Fig1/Table1 把 docid 的离散编码和候选多相关等级的约束式对比项分开，生成 likelihood 既参与解码也用于区分等级。给定 docid 表与具有人标 relevance 的检索集合，收益依等级与语料，不证在线更新索引或跨数据评分一致。

### [Easy2Hard-Bench：按难度分层](https://arxiv.org/html/2409.18433v1)

§§3.1–3.2、4/5 Tables1–3 区分赛事/平台统计与共同模型作答拟合的 IRT 难度，借细粒度切片检验平均分掩盖的易难差距。题目口径、样本名次与模型集合定义估计人口，不能把这些估计当独立于题源、模型或数据泄漏的真值。

### [TokenCache：选择性复用去噪特征](https://arxiv.org/html/2409.18523v1)

§3/Figs2–4/Eqs3–6 将本步/上一步 block 残差可微软组合，拟合冻结 DiT 末端 block 的目标特征；运行时格内按低分 token 用上一次残差，按 token 评分几何均值选 block，再用两阶段 schedule 调全算 anchor。§4 Tables1–3 的 DiT、U-ViT 等 FID/速度随采样配置变化，训练预测器、存储与不规则 gather 成本需另计。Ch24 已有局部预测、全算 anchor 和训练执行掩码，格与评分配方仅报告。

### [Align²LLaVA：先人偏好再模型数据选择](https://arxiv.org/html/2409.18541v1)

§§3.1–3.3 Fig2 与 §4 Tables1–6 先从小批人偏好学习筛选，再用目标 LLM 的选择约束数据。表中部分压缩对照优于随机，筛选信号、目标 LLM 及指标人口耦合，不等同证明偏好代理能移植至别的模型或真实任务；Ch27 数据治理无需新增通论。

### [混合信号加速器的层间激活去噪](https://arxiv.org/html/2409.18553v1)

§III 定点在冻结或保留基线网络的某层间插去噪小模块，训练时施加过程/老化导致的激活噪声代理。§IV TablesI–III 的受限 CNN/层配置及模拟噪声精度比较支持在测试噪声模型内的局部收益；实物芯片、额外延迟、漂移以及其他混合信号域需独立测量。

### [UniKD：统一表征与输出蒸馏](https://arxiv.org/html/2409.18565v1)

§§3.2–3.3、4.2–4.3 Fig2/Tables5–6 将 teacher 的多层激活聚合，然后用公共概率空间的分布监督联合蒸馏；局部特征重建、概率蒸馏和任务损失各有不同消费者。证据在受测 CIFAR/ImageNet/COCO teacher-student 组合、训练预算和架构，统一目标不保证跨目标矛盾消失。

### [ODiMO：训练感知异构加速器映射](https://arxiv.org/html/2409.18566v1)

§IV-A–C Fig3 与 §V 在训练期淡入不同计算单元模拟分支并按输出通道选择 CU，输入表示和算子支持参与延迟/能耗代理。定点量化或 DW/标准卷积组的条件与表不跨 SoC 合并，训练期多分支与测量成本不等同已承诺 GPU/LLM 放置。

### [用检索证据约束澄清问题](https://arxiv.org/html/2409.18575v1)

§§3、5.2.1–5.2.3 Tables2–4 用语料对齐不同查询 facets，再在同 evidence pool 做 leave-one-facet-out。强结果部分用 gold facet 构造检索，属于可得证据上界，不能当真实用户请求只含 query 的效果；词频匹配和 exact match 也不是交互澄清成功率。

### [用序列模型估计有假设的动作干预](https://arxiv.org/html/2409.18581v1)

§§3–6 Fig1/Figs3–4 将混杂和多步动作编码为序列，按所声明前序历史固定一段 action、其余依抽样构造 interventional answer。有效性仍取决标注 DAG、混杂可观测、正值与估计模型，迷宫的真值可用不意味着任意预训练语言模型从文本自动识别因果。

### [SweetSpan：跨模型 span 选择](https://arxiv.org/html/2409.18583v1)

§§2.1–2.2、3–4 Fig2，各候选共读已接受前缀，再各自生成 span，用多个模型在各自 tokenizer 下的 PPL 度量相互支持，处理一端异常再选。多个模型候选与相互评分均收费，先前选择不能全局回退；限定推理集合，不证同算力胜或普遍正确概率。

### [多方对话的接收者和响应评估](https://arxiv.org/html/2409.18602v1)

§§4.1–4.3、5.1–5.2 Figs2–4 将对话文本、互动记录和图表示分别作为同一类会话输入，再分别核 addressee 与响应任务。结构信息改变结果的幅度受模型与 prompt 设计约束，社会交互路径不是事实验证或 agent 动作授权。

### [从不同解码策略生成摘要偏好](https://arxiv.org/html/2409.18618v1)

§§3.1–3.3、4 从同一 SFT 模型的 beam search 和带温度采样形成优次对，再做 DPO。源文忠实性、摘要覆盖与长度分别评估；Table 3 自动评审的胜率不稳定占优，Table 5 小型人评汇总。摘要模型与自动指标仍可共享偏差，样本文体及两个监督阶段有混杂，不能视无人工真值的普遍校准。

### [编程错误生成提示的阴性结果](https://arxiv.org/html/2409.18661v1)

§§3–5 批次比较相同编程活动中原始、已有增强与 LLM 生成提示。以能否解决、时间及学生行为分账，某些前者的主观反馈或文本理解不等客观差。样本与教学环境约束结论，不外推熟练开发者或仓库级 agent。

### [持续学习的实测增量能耗](https://arxiv.org/html/2409.18664v1)

§§3.1–3.2、4.1–4.2、5 Figs3–4 对受测视觉 backbone、增量数据、算法与硬件采样加和能耗，对照最终准确率与累计输入。测量仅作者指定训练段，预训练碳强度、在线推理供能与 wall-clock 等均另计。

### [多音频的相对关系与评测](https://arxiv.org/html/2409.18680v1)

§§3.1–3.2 Table1/Fig2 与 §4 Fig3，通过有顺序的两路语音/环境声音做同任务对比，合成 discriminative 训练缓解特定失分。配对格式与自动/主观评估分属不同人口，模型在此支持多音频关系输入，不表示真实并发通话、时钟同步或全双工。

### [离散机器人动作码本](https://arxiv.org/html/2409.18707v1)

§IV/Fig2 先以 VQ-VAE 离散动作/轨迹形态，再以观测条件预测动作码并由 decoder 还原。§V 的仿真和单 Franka 台架示范为指定任务，t-SNE 只提供相关线索，码本压缩没有保证跨台架语义、碰撞限制或精确控制。

### [SearchDet：长尾开放词汇检测](https://arxiv.org/html/2409.18733v1)

§§3.1–3.3/Figs2–3 让组成 query 的可疑相似类别作为负参考，与基于输入的 matched 正参考一起调 grounding。§4 报送入同 backbone 的特定数据结果，索引覆盖、检索成本与伪负样本要另审，不能把 web hit 等同已校验检测真值。

### [顺序决策时限制分配的可行域](https://arxiv.org/html/2409.18735v1)

§§4.1–4.4 Figs1–3 在固定任一坐标前先描述剩余可行多面体，按当前可行界选下一个动作，并校初始化顺序偏置。声明的线性约束、求界与非空假设是支持；原任务收益不会证明任意在线整数调度或异步 allocator 满足约束。

### [MemFusionMap：几何重叠与在线地图](https://arxiv.org/html/2409.18737v1)

§§3.1–3.3 Figs2–5 将自车坐标运动下的 overlap heatmap、短时 BEV 融合及较长 map query memory 分开。§4 仅定域公开道路地图标注指标；重叠热图不是遮挡穿透、道路长期不变或控制安全证据。

### [Cottention：余弦注意力和递推状态](https://arxiv.org/html/2409.18747v1)

§§3.3–3.6/Eq4–5/Fig2 按行 L2 归一 q/k，对已见 key–value outer product 作递推，以可学长度幂控行尺度；无需保存全部 KV，但需要与 head 维相乘的状态、有符号相似度、有限精度。GPT/BERT/GLUE 测试为替换架构训练与有限基准，不是已训练 softmax 权重的等价部署。Ch14 已有特征映射重排、因果递推与有限状态。

### [TensorSocket：独立训练共用供数](https://arxiv.org/html/2409.18749v1)

§§3.2.3–3.2.5/3.3.1/Fig4 通过 PUB/SUB 发句柄，活跃消费者取出 batch 后 ACK，producer 等 ACK 后释放自己的引用，消费者引用仍负责存活。有限预读只吸收有限进度差，迟到参与者在短开始窗口使其他消费者暂停后追赶，或等下一 epoch；不同 GPU 仍搬运。§4.2–4.4 CPU 受限 ImageNet/音频配置更有益，已有足量 vCPU 的 CLMR 条件吞吐持平，不能替代在独立 shuffle/变换、任意速差或重启条件的验证。

### [图表生成的 VQA 问答评审](https://arxiv.org/html/2409.18764v1)

§§3–5 Figs1–2/Tables2–5 由 ChartQA/PlotQA 对生成图表答题，并以人工分数对照分类汇总，保绘图错误、数字阅读和 VQA judge 误差的混合。低正确可以来自 renderer/生成器或问答模型，用多评审及人工抽验识别而不合并为一个目标。

### [SoKD：面向学生的教师特征](https://arxiv.org/html/2409.18785v1)

§3/Fig2 与 §4 将可微增广策略搜索与师生表征拟合分开，再以区域响应比较师生可对齐范围。图像分类架构与所用损失上的结果不证明某个解释区域真实、额外训练成本可忽略或 LLM 通用。

### [Open-Nav：给定位候选再选择](https://arxiv.org/html/2409.18794v1)

§IV Fig2 和 §V 的独立 waypoint proposer 负责 RGBD 可达候选，开源模型按语言和客观观测选择。原环境/数据的视觉语言转移与真机演示支持有限接口组合，没有授权语言输出任意几何轨迹或涵盖无地图路径误差。

### [MiniVLN：分阶段蒸馏导航](https://arxiv.org/html/2409.18800v1)

§IV Figs2–3 和 §V 区分 teacher 的细粒信息 vs 下游动作 logits/隐藏分布对齐，给定 teacher、任务、数据和学生尺寸才成立。参数/基准准确取舍不等同边缘真实延迟或跨环境鲁棒。

### [ARLBench：环境子集和 HPO 排名](https://arxiv.org/html/2409.18827v1)

§§3.2–3.3/4.1–4.3 Figs1–3 以统一控制 HPO budget 的 gym 式接口取环境子集和 Spearman 相关，验证既有算法在所选环境的对应关系。成本节省依训练 run、seed 和硬件，子集不是任意新算法的可靠排名或方差替代。

### [IDGen：评测试题的判别力选择](https://arxiv.org/html/2409.18892v1)

§§2.1–2.5 Figs1–2/Tables1–2 将 prompt 扩展、题目可用性和作答群体估计区分，保留可区分所选高低模型的题。停止规则及模型分组定义人口，作者 judge 与候选问信息来源重合可能偏，不能当普适学业难度；Ch 测量原则已含对照。

### [Ruler：可复测的长度控制](https://arxiv.org/html/2409.18943v1)

§§3–5 Tables1–2 指定多个长度和独立区间，先量基础模型长度偏差，再使用训练对应 meta length 信号的 Ruler。模型须改训练接口，长度服从不等准确性/摘要完整度，边界依 tokenizer 和评估单位；单目标不证明多约束同时满足。

### [PDFed：生成训练的质量与记忆代理](https://arxiv.org/html/2409.18245v1)

§§3.2–3.3/4、§§5.3–5.4 通过视觉邻近和验证模型构造质量／新颖性代理，再将代理用于无中心异步候选权重筛选。所测 CIFAR/FID/邻近检查不能证明数学隐私、未见分布可靠、能阻止任意泄漏或网络成本已回收。

### [Decoder Inversion：免梯度反演的条件](https://arxiv.org/pdf/2409.18442v1)

精确 v1 PDF §3/Theorems 1–2、§4/Figs2–3 把 E(D(z))−E(x) 作为残差，并对前向迭代／惯性 KM 使用 β-cocoercivity 等条件。Adam 与调步长的实测属于另一个算法证据，几种图像/视频设置的内存与重建不证明实际映射总可逆；保原像素比较、每次编解码费用、不适用时回退显梯度或保近似。Ch24 已有 encoder/decoder 与去噪反演分责，本分支留报告。

### [流形条件下的高维扩散收敛](https://arxiv.org/html/2409.18804v1)

§§2.2/3.1 Theorems6–7、§§4–6 用局部切空间及时间区间分别估计 score；给定光滑紧致流形、密度、噪声窗口和 n 足够时，加权 score 误差率的指数可由内在 d 主导，推到 W1 仍保 √D 因子。此处没有给大型网络的经验参数量、算力或生成图像质量保证。

### [Vision SSM：视觉剪枝保留原扫描间隔](https://arxiv.org/html/2409.18962v1)

§4.1 Eqs5–6、§4.3 与 §5.3 Table4 区分把幸存索引压成相邻位置和让原格仍推进状态。位置图控制 scan，删项不贡献新输入，简化固定转移按间距施加 Ā 的乘方；不能补回原输入。ViM-S 对齐由 75.4% 到 78.8% top-1，而同表相对密集吞吐 1.30x 降至 1.27x，PlainMamba-L3 表中同方向，其他模型/任务有限；实测仍付选择、索引/状态和各层执行开销。

### [扩散收敛率随维度与步数的条件](https://arxiv.org/html/2409.18959v1)

§§2–3 Theorem1/Eq3.1 与 §4 的证明拆分，在指定 schedule、目标一阶矩有限且随步数有多项式界、指定时间加权 L2 score 误差下，TV bound 同时有 d·log³T/T 与 score-error·√logT。仅在近似完美 score 且省略 log 时是约 d/T；比较的是平滑后端点分布，不等任意生成管线的训练步数、墙钟或样本质量。

### [PhysGen：先刚体模拟再视频细化](https://arxiv.org/html/2409.18964v1)

§§3.2–3.4、4 Tables1–3 与 Appendix A/E 将图像估计的二维刚体参数送入 Pymunk，再用合成/重光照视频作拟合引导。Table2 Motion-FID 30.20 在所测强，但 Image-FID 105.70 高于两比较项；单 A40 的约 3 分钟/视频与有限人评不证实时、三维运动或材质力学一致。[作者 09-15 预先演示](https://www.youtube.com/watch?v=lCc1rHePEFQ) 与本日原榜技术正文及表格角色分开。

### [FaithScore: Fine-grained Evaluations of Hallucinations in Large Vision-Language Models v2](https://arxiv.org/html/2311.01477v2)

v1 已有识别描述、拆原子事实、视觉核验和句级汇总；v2 Appendix D 增加 LRV-Instruction 的结果及不同评审路径检查。它把同机制在来源变动时的可比性多证一处，事实拆分误差、模型同源偏差和人工子集的限制仍在。原 Tables4–5 的两种汇总或 GPT-4V 尾部案例均不是新增算法。

### [PromptKD: Distilling Student-Friendly Knowledge for Generative Language Models via Prompt Tuning v3](https://arxiv.org/html/2402.12842v3)

v2/v3 对读后，v3 Appendix B Table9 增加 teacher GPT-2 XL 从 prefix prompt 替换为 LoRA 的受限实证，明确给作者设置下训练参数差别。两种学生拟合仍用同 PromptKD 主路；训练参数量不是同 GPU 时延，表10–12 的规则和差异损失不能全部当新。

### [Think Twice Before Trusting: Self-Detection for Large Language Models through Comprehensive Answer Reflection v3](https://arxiv.org/html/2403.09972v3)

v2/v3 的新增 Appendix Tables10–12 加 white-box token-prob 与 black-box probe 等，以及 TruthfulQA 开放式回答。开放式须用模型集成产生替代响应，改变候选集与 API 开销；AUROC 与 F1 各有目标，评审相关性和该集排序不能当逐条正确性。

### [CausalBench: A Comprehensive Benchmark for Causal Learning Capability of LLMs v2](https://arxiv.org/html/2404.06349v2)

v2 §IV-B/C Tables VI–VIII 与 Appendix VI-A 对 v1 加入变量名＋矩阵数据与背景说明的对照，并显示小中数据可受益、复杂变量分割后可能失败。因果强度 prompt 只是附录探索，不作为已证等价矩阵因果发现；受限数据与口径保留，勿混当前 v3。

### [RoLoRA: Fine-tuning Rotated Outlier-free LLMs for Effective Weight-Activation Quantization v2](https://arxiv.org/html/2407.08044v2)

v2 §4.3 Table5 新以 W4A4/W4A8 的 LLaMA2-7B 对比 RoDoRA；微调成本在另一 matched 配置中单测。between-block 旋转、Layer 内旋转和原融合论证来自 v1，不是本窗发明。新表限模型、量化器、rank 和任务，不以权重量化或 activation 分布推断任意 kernel 的净加速。

### [Fishing for Magikarp: Automatically Detecting Under-trained Tokens in Large Language Models v2](https://arxiv.org/pdf/2405.05417v2)

精确 v2 PDF Appendix 指标比较与新增 Table2 给多模型的 top 2% 候选、同一验证阈值下的确认数。v1 已有嵌入类代理与频次关系，v2 量化不同代理在固定筛选人口下并无一致复杂度收益；这些诊断计数不是真实训练 tokenize 覆盖或未知模型的证书。本窗只留受限对照和检测边界。

## 5. 缺口与下一步

**本窗终态保留项。** §2 所列 OpenAI Research、Anthropic Research/News 后段、Google Research、Meta FAIR、智谱、ERNIE 与 MiniMax 历史目录无法闭合，Seed 限页有未返条目。恢复需要同日官方研究目录、能证同一日期窗口的一手事件切片，或具名漏条的原始公开正文；取得后只定点重开对应来源。Kimi 的 09-30 功能日志可支撑版本，工具消息结构仍需当期原始 API 文档或同版本当期代码；只重开该事件的接口证据。混元整源与已停止的已知 Google/OpenReview 身份仅按相应明确授权及原入口恢复处理。本窗保留项不用于正面证据、Books 或无遗漏断言。

**窗外移交。** NVIDIA NVLM-D-72B 的权重、tokenizer 和加载代码首公开在北京时间 10-01，归 10-02 报告；CogVideo #383 的合并也属该窗。OpenAI 10-01 旧金山 DevDay 的现场公开落北京时间 10-02，归 10-03 报告。旧 RSS 标签与实际活动时间分开。

## 6. 复核

复核者：/root（非作者）

结论：通过

独立核 09-30 两份原榜字节相同、三角色 365/60/265，DataCite 登记范围及 PDFed 的首公开区间。核全部 51 家族的原稿、修订对读、发布工件和证据边界。六组重要修订都保留原版本已有的方法。复核 #383、Kimi、Vertex Preview 和 Meta 数据集身份，纠正 DevDay 跨日归属。分层抽查 DPK 早公开、PTQ4DiT/TinyVLA 无新机制、应用题域与保留的安全范围；其余普通排除无逐项重读。

Ch22 Vision SSM 与 Ch27 TensorSocket 实际写后分别回读各一段及原相邻段。前者限定删项仍按位置推进的固定转移直观及实测对齐，后者区分批次到达 ACK 与消费者持有的生命周期。对应 index `15e61393dc98196100c5dfc07550db8afa29e8c8`、`e221f03517e0716b79a2c8ce0ebf995a917b157f` 一致。V3、仓库内链接和 Git 空白检查通过。
