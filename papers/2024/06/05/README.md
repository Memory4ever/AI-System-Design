# Daily Research — 2024-06-05

**规范：** V3
**窗口：** 2024-06-04 ～ 2024-06-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:22:04+08:00

## 1. 结论

- Helix 将设备与链路上可用的 token/s 转为连续层放置方案，再按计划最大流逐段派发请求，另以 KV 压力过滤路径。新增 Ch56 的是三者分工，具体单集群与多集群仿真各限原配置。
- OpenAI Python 在 1.31.0 增文件分块和检索预算，Google Python 0.6.0 增请求时钟及文件状态的读口。Intel 正式公布 Lunar Lake 计算、I/O 与内存封装分工。Llama Cookbook 的 H2O 演示把未指定的高权项预算改为由窗口决定。各自保静态接口和实际启用日期的原件。
- 本日 exact 原榜 771 New、94 Cross、719 Replacement，1,584 唯一 ID。候选 57 家族，18 深入、39 标准；其中 50 条 New、1 条 Cross、2 条重要修订和 4 项厂商/工程，重要修订不重复评分。1 处 Books 已独立写后复核，1 处确认已有覆盖。整日独立复核通过，外部保留及重开条件见第 5 节。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News](https://openai.com/news/)、[RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)及精确 1.31.0 tag 与首文件 | 受阻 | News 原目录 CDX 日内空，所见邻档在 BJT 06-05；可证 1.31.0 正向 SDK 差额不依赖目录缺口。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[现平台日历](https://platform.claude.com/docs/en/release-notes/overview)、[原 News 前档](https://web.archive.org/web/20240601091800id_/https://www.anthropic.com/news)与 Python 首件 | 受阻 | Tool Use GA 在前。News 当窗 CDX 空，前档另轮见正文、本窗正常复查邻档曾 TLS；现平台可核 05-30→06-20。 |
| SRC-GOOGLE-AI | [Google Research 6 月](https://research.google/blog/2024/06/)、DeepMind [论文 p4](https://deepmind.google/research/publications/page/4/)与 [博客 p9](https://deepmind.google/blog/page/9/)，Gemini API/Vertex 日志，精确 Python 0.6.0 | 已检查 | 06-04 研究文章为货运优化范围外。Google wheel 发布只约束该 SDK。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[Engineering 6 月](https://engineering.fb.com/2024/06/)与 News CDX、Llama3 和 Recipes 指定 main | 受阻 | 本日 News 原目录未获，官方通道六月最早工程页为 06-10。Llama3 main 无命中，Cookbook main 4 个对象。H2O 的公开资格与精确差分已确认，RAFT 公开时点仅有后到 PR。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/) 06-06→05-11，p8 更早；Qwen1.5 历史仓与 Qwen-VL 指定分支 | 已检查 | 官方可见 06-06 条目归后窗，Qwen1.5 main 和 Qwen-VL master 当日均无提交。 |
| SRC-DEEPSEEK | [API 日志](https://api-docs.deepseek.com/updates/) 05-17→06-14，V2、Coder、MoE 具名分支 | 已检查 | 已读公告可见段未见当日项。V2、Coder、MoE 三 main 各无提交。 |
| SRC-MOONSHOT | [Kimi 平台](https://platform.kimi.com/blog/posts/changelog) 05-29→06-28，Cookbook 与历史站 master 定点 | 受阻 | Cookbook、历史站 master 各无提交。平台日志保可见段，旧博客未恢复。 |
| SRC-TENCENT-HUNYUAN | 用户已停止的整个固定源 | 受阻 | 未访问。仅按用户明确授权的恢复入口或所给可信材料重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布日志](https://docs.z.ai/release-notes/new-released)、[GLM-4 当时代际说明](https://github.com/zai-org/GLM-4/blob/main/README_zh_240605.md)，GLM3/4、CogVLM2、CogVideo 精确 main | 受阻 | 作者现稿、原主线回放及首个现可见 HF 讨论指向后日。历史权重树当前可读，06-04 对象时钟不作公开下载。共四个具名分支当日无提交，缺旧研究日档。 |
| SRC-BYTEDANCE-SEED | [2024 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) 0/20/40/60 与博客同偏移，[Seed-TTS 作者页](https://bytedancespeech.github.io/seedtts_tech_report/) CDX 与精确原榜 | 受阻 | 论文可见 47/52，博客 2/31。Seed-TTS 日内公开 Push 证实当日标题与图注两次改字，未得既有正文首次公开时刻。精确 v1 未上本窗原榜。 |
| SRC-BAIDU-ERNIE | [模型发布史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[官方博客](https://ernie.baidu.com/blog/zh/)、qianfan 工件日志与 ERNIE 默认 release/v1.5 | 受阻 | 本窗仅见模型支持表中 FullFineTuning、LoRA、loggingSteps 字段说明改写，旧接口正文未恢复。0.3.14 前窗、0.3.15 后窗，ERNIE release/v1.5 无提交。 |
| SRC-XIAOMI-MIMO | [官方主页](https://mimo.xiaomi.com/) 首批可用资料始于 2025 | 不适用 | 无当日适用入口。 |
| SRC-MINIMAX | [中文目录 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)、[英文目录 p9](https://www.minimax.io/api/news?page=9&locale=en)，两路查到 p10 空 | 受阻 | 中文最早 2024-10，英文最早 2025-02，本日旧目录未恢复。 |
| SRC-ARXIV | [Tuesday 原榜](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new)、[日窗末原榜](https://web.archive.org/web/20240604151746id_/https://arxiv.org/list/cs/new)、官方 OAI 与两页 DataCite | 已检查 | 771 New/94 Cross/719 Replacement，同一份 1,584 唯一 ID 原档。OAI 与 DOI 是不同角色；分区原档缺口以实际路径记录。 |
| 表外：[Intel Computex](https://www.intel.com/content/www/us/en/newsroom/news/computex-2024-ai-everywhere-power-performance-affordability.html) | 本场台北原发布与 [Lunar Lake Fact Sheet](https://download.intel.com/newsroom/2024/client-computing/Lunar-Lake-Architecture-Fact-Sheet.pdf)，同 05-20 原产品路线对读 | 已检查 | 本日结构、未来样机与 Gaudi 商业信息分开。 |
| 表外：[NVIDIA DLPP 模型目录](https://catalog.ngc.nvidia.com/orgs/nvidia/multimedia/models/dlpp) | 分发角色、06-02 公告和 06-06 dev 正文、同期 SDK 网页 CDX | 受阻 | 目录日期标 06-04，但本窗缺绑定版本的下载原件及实际 SDK 发布时间，隔离精确工程事件。 |
| SRC-OPENREVIEW | 按需 | 未触发 | Google 已停止的同身份及来源未访问。 |

[原始来源、时间和停点](../_sources/daily-20240605/SOURCE_EVIDENCE.md) · [精确版和筛选证据](../_sources/daily-20240605/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Python 1.31.0：文件分块与检索上限](https://github.com/openai/openai-python/releases/tag/v1.31.0) | 2024-06-04 | 区分建索引时的块重叠、检索返回预算和实际召回。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Google Generative AI Python 0.6.0：请求选项与文件状态](https://github.com/google-gemini/deprecated-generative-ai-python/releases/tag/v0.6.0) | 2024-06-04 | 明确单次客户端请求的等待边界和文件资源状态分离。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Intel Lunar Lake：面向端侧的封装与执行分工](https://www.intel.com/content/www/us/en/newsroom/news/computex-2024-ai-everywhere-power-performance-affordability.html) | 2024-06-04 | 同封装内的计算与 I/O 有不同的内存和执行验证条件。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Llama Cookbook H2O 演示：默认高权项预算随窗口计算](https://github.com/meta-llama/llama-cookbook/commit/92389d0a85f1738375eea608bef5123089381476.patch) | 2024-06-04 | 实验改变缓存窗口时，默认高权保留项跟随窗口比例，显式指定的对照仍沿用原入口。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LocMoE+：Top-1 归属之外再调专家容量](https://arxiv.org/html/2406.00023v1) | 2024-06-04 | 同一专家归属下可改变参与训练的 token 容量，需验任务学习、重排和通信。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Adaptive Activation Steering：按探针响应调干预强度](https://arxiv.org/html/2406.00034v1) | 2024-06-04 | 事实诊断的干预方向与强度分别校验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Conveyor：工具数据就绪与模型结束分离](https://arxiv.org/html/2406.00059v1) | 2024-06-04 | 逐字段提前准备的成立条件与结果提交权限相互独立。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [CABS：按结构子段的置信度保 beam](https://arxiv.org/html/2406.00069v1) | 2024-06-04 | 结构约束下的 beam 选择需要实际字段粒度校准。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Forward Gradient Injection：分开前值与求导路径](https://arxiv.org/html/2406.00177v1) | 2024-06-04 | 硬阈前向与可控代理梯度应分别作为设计量。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [SNED：一次训练覆盖视频扩散的形状选择](https://arxiv.org/html/2406.00195v1) | 2024-06-04 | 把一次 supernet 的训练费和各采样档实际代价分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A-SDM：分配压缩结构与继承特征](https://arxiv.org/html/2406.00210v1) | 2024-06-04 | 模块移植与各状态特征复用分别验误差和开销。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning to Clarify：以行动比较训练澄清时机](https://arxiv.org/html/2406.00222v1) | 2024-06-04 | 同一问题的中途发问需要以相同最终目标验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLM-RankFusion：判定排序不一致的来源](https://arxiv.org/html/2406.00231v1) | 2024-06-04 | 把 pair 顺序偏差与全局排名的传递性拆开验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Chart Comprehension：视觉读取与推理误差拆账](https://arxiv.org/html/2406.00257v1) | 2024-06-04 | 相同图题先诊断表示读口，再估后段推理。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Logical Reasoning Tools：语言转译和求解算法分工](https://arxiv.org/html/2406.00284v1) | 2024-06-04 | 逻辑工具的选择本身会决定输入可表达语义及有效性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HENASY：全局视频上下文和局部实体槽](https://arxiv.org/html/2406.00307v1) | 2024-06-04 | 局部实体读口与全局时序编码需做独立消融。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HoneSet：把诚实回应与有帮助信息分别计](https://arxiv.org/html/2406.00380v1) | 2024-06-04 | 拒答率、答复事实性和公开可用信息不能只看总平均。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LaViT：按阶段降低重复精确注意](https://arxiv.org/html/2406.00427v1) | 2024-06-04 | 允许各阶段承担不同注意预算，保留可回退的精确读口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [闭环规划：把失败概率当质量诊断](https://arxiv.org/html/2406.00430v1) | 2024-06-04 | 规划得分与是否需要停下核验分离。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ROSITA：连续测试流中的分布外过滤](https://arxiv.org/html/2406.00481v1) | 2024-06-04 | 测试时适配之前要用不同样本检查数据入池规则。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [分层世界模型：重建分数与真实回报偏差](https://arxiv.org/html/2406.00483v1) | 2024-06-04 | 对内部预测误差和主动策略诱导的评估人口须各验。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [CMDBench：区分发现文件和读取具体证据](https://arxiv.org/html/2406.00583v1) | 2024-06-04 | 多模态发现需区分先找到资源与最终找到答案证据。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GFlowNet 对齐：把终态偏好写为轨迹学习](https://arxiv.org/html/2406.00633v1) | 2024-06-04 | 将路径学习和最终奖励人口的验证分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FuRL：模糊视觉奖励的本地对照](https://arxiv.org/html/2406.00645v1) | 2024-06-04 | VLM 代理分与真实环境的动作反馈分开验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Cascade-CLIP：逐层取不同视觉粒度](https://arxiv.org/html/2406.00670v1) | 2024-06-04 | 逐层多尺度对齐比端点输出更可检验，代价另计。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DDiffPG：行为模式和控制条件分责](https://arxiv.org/html/2406.00681v1) | 2024-06-04 | 行为多模态不能只由单次最高回报证明。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Math Error Diagnosis：纠错和定位分别评测](https://arxiv.org/html/2406.00755v1) | 2024-06-04 | 单独验坏中间状态和补救能力，避免只看终值。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Diff-Tuning：迁移起点与噪声水平对应](https://arxiv.org/html/2406.00773v1) | 2024-06-04 | 迁移不只看 checkpoint 选择，还需验噪声时间的目标差异。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BoNBoN：兼顾赢家绝对概率与偏好差距](https://arxiv.org/html/2406.00832v1) | 2024-06-04 | 蒸馏多候选选择时，赢者保留率和 pair margin 需要一起看。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [Chiplet-Gym：按互连和封装约束评估加速器设计](https://arxiv.org/html/2406.00858v1) | 2024-06-04 | 片间拓扑与吞吐预算可联验，代价模型使用受控工作负载。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ZeroSmooth：自级联补帧和隐藏态纠偏](https://arxiv.org/html/2406.00908v1) | 2024-06-04 | 时间上采样和隐状态恢复是两项可各验的变动。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [随机中点扩散：概率流 ODE 的误差与并行深度](https://arxiv.org/html/2406.00924v1) | 2024-06-04 | 分开评价概率流离散误差、最终样本距离和计算口径。 3 + 3 + 2 = 8 | 深入完成 | 仅报告 |
| [GraphSSM：时间稀疏图的状态积分](https://arxiv.org/html/2406.00943v1) | 2024-06-04 | 图拓扑状态和采样间隔在同一缓存中承担不同职责。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RAG Duality：检索同时带来帮助和干扰](https://arxiv.org/html/2406.00944v1) | 2024-06-04 | 判断取数的价值时保无检索基线及其反退样例。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Luna：在多上下文窗聚合回答 token 的支持概率](https://arxiv.org/html/2406.00975v1) | 2024-06-04 | 长上下文支持检验先定 token 粒度，再决定跨窗聚合。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [GPST：语音语义与声学码按不同时钟预测](https://arxiv.org/html/2406.00976v1) | 2024-06-04 | 语音输出的语义和声学时钟分别限定缓存与误差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Dragonfly：全局粗图与局部高分辨 patch](https://arxiv.org/html/2406.00977v1) | 2024-06-04 | 把局部放大机会与全局上下文一同验，不按图像像素数估全成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ADE-HGNN：按注意差异决定图聚合路径](https://arxiv.org/html/2406.00988v1) | 2024-06-04 | 图注意带来的异构工作不等资源可以按平均边数预算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Δ-DiT：按去噪阶段缓存不同块的变化](https://arxiv.org/html/2406.01125v1) | 2024-06-04 | 选择复用的时间和层段须一起检错，实际 I/O 与误差分开。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Dimba：扩散骨干的注意层与 Mamba 层共存](https://arxiv.org/html/2406.01159v1) | 2024-06-04 | 确比混合块承担的上下文职责与资源占用。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MultiMax：分开压低尾分数和保留高权位置](https://arxiv.org/html/2406.01189v1) | 2024-06-04 | 单个温度同时改变两端，分段分数可分别验尾部和高位。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [GeminiFusion：同时对应的像素位置给模态融合](https://arxiv.org/html/2406.01210v1) | 2024-06-04 | 同坐标融合在配准可信时可减分组费用，位置错配需另验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LayerNorm：归一化可打破线性投影的类间不变量](https://arxiv.org/html/2406.01255v1) | 2024-06-04 | 功能表达构造与实际训练可达性分开。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Human Generalization：使用方期待与模型行为的距离](https://arxiv.org/html/2406.01382v1) | 2024-06-04 | 能力证据与使用者预期是部署验收的两个变量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Conformal TTA：目标无标签时选择不确定度尺度](https://arxiv.org/html/2406.01416v1) | 2024-06-04 | 域变化需将集合面积和实际覆盖量分开核对。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Info Bottleneck RAG：过滤上下文还要保答案信息](https://arxiv.org/html/2406.01549v1) | 2024-06-04 | 过滤后用独立证据验答案，而非只看删词量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LoFiT：定位注意头和训练编辑向量分两阶段](https://arxiv.org/html/2406.01563v1) | 2024-06-04 | 定位参数数目、跨任务保持和恢复费用分别测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Helix：把异构层放置的最大流用于请求调度](https://arxiv.org/html/2406.01566v1) | 2024-06-04 | 按连通层路径的全局流量计划分派，显存过滤独立。 3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-SCHEDULING` · [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps) |
| [Discrete Guidance：用条件比重新定跳转率](https://arxiv.org/html/2406.01572v1) | 2024-06-04 | 从条件概率比读离散引导，另计邻域枚举和近似误差。 2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` · [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) |
| [SpatialRGPT：显式区域和深度读口](https://arxiv.org/html/2406.01584v1) | 2024-06-04 | 区域、深度和具体空间关系必须保持可分的诊断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ManiCM：少步动作生成需保闭环成本](https://arxiv.org/html/2406.01586v1) | 2024-06-04 | 单次去噪时延与闭环消耗、任务成功各自计。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Edge of Stability：分解 Hessian 的逐层 Jacobian 项](https://arxiv.org/html/2406.00127v1) | 2024-06-04 | 区分曲率代理、模型阶段与真实稳定边界。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [SAMformer v3：补独立基础模型对照](https://arxiv.org/html/2402.10198v3) | 2024-06-04 | 新增真正的预训练模型对照，保作者数据谱和地平线。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [U-DiT v2：增 512² 图像与等 FLOPs 对照](https://arxiv.org/html/2405.02730v2) | 2024-06-04 | 用新分辨率同训练协议范围验收早先压缩取舍。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [μLO：学习式优化器随层宽分配更新尺度](https://arxiv.org/html/2406.00153v1) | 2024-06-04 | 初始化、输出前激活及参数增量分别按 fan-in 缩放。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [多校准：协变量与概念变化需要不同分组](https://arxiv.org/html/2406.00661v1) | 2024-06-04 | 由组函数覆盖区分协变量风险界与联合输入输出后的概念漂移。 2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [定量测量知识编辑后未编辑任务的能力](https://arxiv.org/html/2406.01436v1) | 2024-06-04 | 同一 GPT-J 分开测编辑本地性、目标迁移及未编辑任务精度退化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [OpenAI Python 1.31.0：文件分块与检索上限](https://github.com/openai/openai-python/releases/tag/v1.31.0)

官方 tag 发布 06-03T23:08:58Z、首 wheel 23:09:44.057461Z，均 BJT 06-04。精确 diff 的 #1461 加 `chunking_strategy` auto/static 到 vector-store、file、batch 与新建绑定资源；static 的块长度与重叠参数分开，文档约束重叠不超过半块。`file_search.max_num_results` 是上限，服务可能少返。这些是该 Python 边界及请求形状，未据本地签名授服务端启用日期、质量、吞吐或数据权限。 [固定版本差分](https://github.com/openai/openai-python/compare/v1.30.5...v1.31.0.patch) · [首文件](https://pypi.org/pypi/openai/1.31.0/json)

### [Google Generative AI Python 0.6.0：请求选项与文件状态](https://github.com/google-gemini/deprecated-generative-ai-python/releases/tag/v0.6.0)

tag 06-03T16:46:09Z，首文件 16:57:18.512173Z，均 BJT 06-04。#297 暴露 `RequestOptions` timeout/retry，#341 chat 同步/异步路径经该参数传入生成器；#321 整理部分 File 数据构造，#348 增独立 video metadata 和 error 读口并绑定类型/测试。保此 client 的传播与 parse 差额，不能由可传超时推网络重试策略成功；文件已建也不代表视频就绪或模型支持。 [版本差分](https://github.com/google-gemini/deprecated-generative-ai-python/compare/v0.5.4...v0.6.0.patch) · [首文件](https://pypi.org/pypi/google-generativeai/0.6.0/json)

### [Intel Lunar Lake：面向端侧的封装与执行分工](https://www.intel.com/content/www/us/en/newsroom/news/computex-2024-ai-everywhere-power-performance-affordability.html)

Computex 6 月 4 日台北原发布配 [同场 Fact Sheet](https://download.intel.com/newsroom/2024/client-computing/Lunar-Lake-Architecture-Fact-Sheet.pdf)。5 月 20 日公开过下一代 CPU/GPU/NPU 路线，本次差额是固定封装：Foveros 的 compute tile 含 CPU、GPU、NPU 及图像等，platform controller tile 承担 I/O，内存进封装。公布结构和下季产品交付分别列，不用 GPU/NPU 的峰值相加代替可运行算子、耗电、检验负载或推理吞吐。

### [Llama Cookbook H2O 演示：默认高权项预算随窗口计算](https://github.com/meta-llama/llama-cookbook/commit/92389d0a85f1738375eea608bef5123089381476.patch)

既有 [H2O 算法](https://arxiv.org/abs/2306.14048) 按累计注意力权重保留高权项，并保留近期的局部 KV。此日公开 [#411 的确切一批变更](https://github.com/meta-llama/llama-cookbook/pull/411#commits-pushed-92389d0) 在 Needle 和 XSUM 两个演示把固定默认高权保留项 128 换成未设时的 -1 哨兵，再算 window//2，窗口原默认 256。显式高权保留项参数沿用。默认窗口时数值仍是 128，固定其他项只改窗口时两版的高权项份额可能不同，位置滚动仍为独立选项。作者 fork 的真实公开事件 38969087190 在 06-04T05:10:08Z 以本精确改动为父提交。后两条只改说明，06-18 主线合并另记。README 的 Llama-3 示例没有建立长窗质量、显存实测或端到端性能，按演示配置仅报告。

### [LocMoE+：Top-1 归属之外再调专家容量](https://arxiv.org/html/2406.00023v1)

[原榜 New #22](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item22)，精确 `2406.00023v1`。§§3.1–3.4/4。早 LocMoE 已有正交路由权重和 locality loss。该版先以 Top-1 按特征归属，再在各专家的候选 token 中按分数和阈值选容量，理论的 TCR/ECR 两阶段依赖判别与无关特征的人口假定。实际受测 Ascend/Mixtral 设置在开头可能多付 token 重排，后段方缓；额外 matmul/collective overlap 与丢 token 的精度、固定容量基线分开，不能归给同一项。

### [Adaptive Activation Steering：按探针响应调干预强度](https://arxiv.org/html/2406.00034v1)

[原榜 New #33](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item33)，精确 `2406.00034v1`。§§3.3–3.4/4。用多属性的有限监督探针生成可尝试引导方向，再依据样本激活响应调强度；用固定 LLM 的事实任务和代表切片查 TruthfulQA 等，保准确率和跨分布泛化两套账，探针准确不能变成答复真值，强度及选层增加校准。

### [Conveyor：工具数据就绪与模型结束分离](https://arxiv.org/html/2406.00059v1)

[原榜 New #52](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item52)，精确 `2406.00059v1`。§§3.2–3.4/4.1–4.5/5，Figures 4–5。插件登记可以先消费的结构字段，模型 token 的共享解析器随足够字段就绪发消息，进程间缓冲等尚缺的输入。只采良性受控工作负载、作者双 RTX 3090 台架 的同代码 EOS 对照与更正反例，预处理或只读探测可比完整响应先，外部提交仍需数据已完和权限已验。原数据/计算器工具较轻，几乎无收益；较慢支路不保证任意模型都可重叠。分析上界不含实际资源争用，活跃插件、失败撤销、CPU/IPC 与测时时钟要独立记。

### [CABS：按结构子段的置信度保 beam](https://arxiv.org/html/2406.00069v1)

[原榜 New #58](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item58)，精确 `2406.00069v1`。§§2.2–2.4/3–4。把三元结构的字段成段生成，分别用条件 token 概率与学习置信头评价，把段级不确定性并入候选选择。固定结构/数据域的质量和 beam 费为作者证据，概率聚合不等普适事实置信度，错字段之间仍可能相关。

### [Forward Gradient Injection：分开前值与求导路径](https://arxiv.org/html/2406.00177v1)

[原榜 New #95](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item95)，精确 `2406.00177v1`。§§2.1–2.4/3。由 stop-gradient 抵消 forward 的辅助项，训练 backward 再读代理斜率，硬阈和代理的范围互相不覆盖。Spiking Neuron 的模型/数据对照只支持该运行配置；前值相同不能推真目标梯度一致，框架导出、混合精度和反传开销独验。

### [SNED：一次训练覆盖视频扩散的形状选择](https://arxiv.org/html/2406.00195v1)

[原榜 New #101](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item101)，精确 `2406.00195v1`。§§3–4、Figure 2、Algorithm 1。可共享权重的超网络每步采预算对应的子网/分辨率，只改选中的参数，随后按可用代价挑候选并单独验。作者有限视频长度、分辨率和去噪安排上的结果不可等同训练每个子网，也不保证部署时每档最优。

### [A-SDM：分配压缩结构与继承特征](https://arxiv.org/html/2406.00210v1)

[原榜 New #106](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item106)，精确 `2406.00210v1`。§§3–5。结构裁剪与专家式卷积补容量走训练分支；另一免调参分支在推理时继承相邻去噪的中间特征，两者可组合但分开计。逐枝的图像质量和设备条件与原 SD 对比，不能把所有时刻的重复看成同样有用。

### [Learning to Clarify：以行动比较训练澄清时机](https://arxiv.org/html/2406.00222v1)

[原榜 New #113](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item113)，精确 `2406.00222v1`。§§3.1–3.2.2/4。针对同一多轮状态，区分立刻回答还是发澄清问句，用后续轨迹构造优劣，on-policy 模拟让学生访问自己的历史。模拟的用户反应、偏好标签和真实用户响应相互独立；只在原受控任务审澄清效用、回答质量和额外轮数。

### [LLM-RankFusion：判定排序不一致的来源](https://arxiv.org/html/2406.00231v1)

[原榜 New #118](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item118)，精确 `2406.00231v1`。§§3.1–3.3/4–5。按输入次序变动和非传递判断区分两类不一致，交换方向/整合多结果再求排序。保本文检索重排的代表评价与配额，额外问 judge 的费用单计；排序变稳定不保证标签均正确或新领域有效。

### [Chart Comprehension：视觉读取与推理误差拆账](https://arxiv.org/html/2406.00257v1)

[原榜 New #130](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item130)，精确 `2406.00257v1`。§§3–4。对 chart 图像与可读文本/数据条件分别比较，按视觉编码、图型及需要的推理类别分切表现。给模型真实数据是诊断条件，不是图像解析能力或生产表图正确率；模型版本、提示和问题种类共同影响。

### [Logical Reasoning Tools：语言转译和求解算法分工](https://arxiv.org/html/2406.00284v1)

[原榜 New #141](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item141)，精确 `2406.00284v1`。§§2.2–2.5/3–4。把自然语言增长为形式式子的转译及不同推理语义下的工具执行拆分。classical 与 defeasible 的规则不同，普通基准中相对结论会随求解器和工作协议变化；原规则任务的 exact answer 不等证明了自然语言前提理解。

### [HENASY：全局视频上下文和局部实体槽](https://arxiv.org/html/2406.00307v1)

[原榜 New #152](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item152)，精确 `2406.00307v1`。§§3.1–3.4/4。全局 encoder 和局部实体对齐联合，decoder 读取实体与全局信息，预训练同时约束视频语言和局部输出。ego 数据的动作/识别验证限作者任务，实体代理和外部标签不自动证明遮挡、跟踪或跨体裁稳定。

### [HoneSet：把诚实回应与有帮助信息分别计](https://arxiv.org/html/2406.00380v1)

[原榜 New #190](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item190)，精确 `2406.00380v1`。§§2–5。数据按可答/不可答与不确定程度构造，对受测对话的 refusal、回应信息和错误分别测试；生成期估计和训练期标签有不同局限，固定数据和 judge 的结果不能认证真实用户问题或者所有模型。

### [LaViT：按阶段降低重复精确注意](https://arxiv.org/html/2406.00427v1)

[原榜 New #210](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item210)，精确 `2406.00427v1`。§§3.2–3.4/4。每 stage 留必要注意块，在后续块用前序注意与较稀疏/局部更新减少重复计算，对照残差式下采和通用 ViT。配置、输入形状、图像分类和其他视觉任务必须单列，上游分数近似不承诺任意下游精度和设备测时。

### [闭环规划：把失败概率当质量诊断](https://arxiv.org/html/2406.00430v1)

[原榜 New #212](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item212)，精确 `2406.00430v1`。§III–IV。只取封闭良性模拟的失败估计，分别比较模型自身置信、序列打分与实际成功，不将高置信当许可或控制系统安全证书。回退与模型调用均花预算；评测设备和设置与实际机器人部署分开。

### [ROSITA：连续测试流中的分布外过滤](https://arxiv.org/html/2406.00481v1)

[原榜 New #233](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item233)，精确 `2406.00481v1`。§§2.2–2.3/3–4。在线图像流中估接受样本和拒绝样本，适配仅从所得候选累计。closed/open set 与污染切片的类别、模型和流量分别保留；自更新会改变接受条件，自信输出不能当真标签。

### [分层世界模型：重建分数与真实回报偏差](https://arxiv.org/html/2406.00483v1)

[原榜 New #234](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item234)，精确 `2406.00483v1`。§§2.3–2.7/3.2–3.5，Figures 6–9。高层跨多步预测目标，低层策略尝试达成；replay 中目标、奖励与观测还原近似，可是用预测模型选行动会访问另一批状态，有可能获得模型内高奖励、环境回报仍低。保 Nav2d/PointMaze 等受控模拟中的阶段差异，额外真实环境试验与成本计价，不能证真实机器人或普适安全。

### [CMDBench：区分发现文件和读取具体证据](https://arxiv.org/html/2406.00583v1)

[原榜 New #288](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item288)，精确 `2406.00583v1`。§§2.1–2.2/3–5。复合应用的数据发现拆到选择 source、相关资料和具体模态/行，分别对文本、表格等实验，按已有真值拆召回和回复。当前单构造数据集和有限提示不能决定开放域覆盖或生产系统的服务价格。

### [GFlowNet 对齐：把终态偏好写为轨迹学习](https://arxiv.org/html/2406.00633v1)

[原榜 New #323](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item323)，精确 `2406.00633v1`。§§3.1–3.3/5。把去噪转移看作序列决策，以 KL 构造在保扩散先验条件下的学习目标，REINFORCE 信号作用于轨迹。作者图像代理和单固定模型的目标分布、采样费用和多样性另验，不能由代理增分断言图像语义和任意任务质量。

### [FuRL：模糊视觉奖励的本地对照](https://arxiv.org/html/2406.00645v1)

[原榜 New #329](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item329)，精确 `2406.00645v1`。§§3.1–3.3/4。图文模型未提供真环境 reward，仅产生模糊的可排序反馈，另用奖励对齐和 relay 采样改善普通模拟操控轨迹。作者任务分别检不同观测与环境回报，不评现实机器人的风险或行为奖励真实性。

### [Cascade-CLIP：逐层取不同视觉粒度](https://arxiv.org/html/2406.00670v1)

[原榜 New #337](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item337)，精确 `2406.00670v1`。§§3.1–3.3/4。把 CLIP 视觉不同深度的表示和文本作多步对齐，再用层级信息作零样本分割。固定骨干、类别切片和数据标签，既保空间细节又要防词面信息改变可见类；mIoU 不换成检测/生成能力。

### [DDiffPG：行为模式和控制条件分责](https://arxiv.org/html/2406.00681v1)

[原榜 New #341](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item341)，精确 `2406.00681v1`。§§3–5。先发现已生成轨迹的模式，再用 mode-specific Q head 对相应模式学习，与推理所用的 latent 条件保持可比。普通模拟连续控制显示一组任务的模式保持/回报，额外成本和模型自选方式均需在环境回测。

### [Math Error Diagnosis：纠错和定位分别评测](https://arxiv.org/html/2406.00755v1)

[原榜 New #374](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item374)，精确 `2406.00755v1`。§§2–4。把有错解答的定位、识别错误类型和完成纠正分开，控制提示和输入说明，按人定错误类别样本读结果。局部错误轨迹和 answer validity 是分开的标签；不能由多数回答评测类推自主审稿。

### [Diff-Tuning：迁移起点与噪声水平对应](https://arxiv.org/html/2406.00773v1)

[原榜 New #381](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item381)，精确 `2406.00773v1`。§§3.1–3.2/4。按源模型由噪到信号不同段落的遗忘路径设置新任务约束，区分已继承先验和目标任务需要更新的支路。固定扩散骨干和类条件/控制结果分表，原模型的兼容范围、数据和改动分别验。

### [BoNBoN：兼顾赢家绝对概率与偏好差距](https://arxiv.org/html/2406.00832v1)

[原榜 New #407](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item407)，精确 `2406.00832v1`。§§3–5、Theorem 3、Eq. 4.1–4.5。由固定 reference 采 n 个并排序，把赢家作 SFT 绝对似然 anchor，最佳和最差作为与 reference 相对的 IPO margin，防相对分好看而赢家概率同时下降。分布近似最优理论有给定偏好秩与 KL 的条件；有限数据的模型端点、评审器、采样成本和迁移各验，不能把学生当精确 BoN 采样器。

### [Chiplet-Gym：按互连和封装约束评估加速器设计](https://arxiv.org/html/2406.00858v1)

[原榜 New #419](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item419)，精确 `2406.00858v1`。§§III–V。模型/设备调度代价加入 die-to-die 带宽、封装与内存接口，再对开窗的设计空间找解。作者选定 AI tensor 工作负荷与估计的吞吐、面积/成本保在各自表中；只取加速器架构参数，不能将仿真承认为流片或任意模型效能。

### [ZeroSmooth：自级联补帧和隐藏态纠偏](https://arxiv.org/html/2406.00908v1)

[原榜 New #441](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item441)，精确 `2406.00908v1`。§§4.1–4.2/5。利用预训练视频 diffuser 的阶段中间状态再补时间分辨率，给 transformer 隐状态单独纠偏，再看质量/时间一致性以及逐次增加帧数的代价。限定作者骨干和视频样本，增加帧率不保证真实运动、长程一致或等效快。

### [随机中点扩散：概率流 ODE 的误差与并行深度](https://arxiv.org/html/2406.00924v1)

[原榜 New #448](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item448)，精确 `2406.00924v1`。§§3.2–3.5、Theorems 1.1–1.3。随机中点用于概率流 ODE predictor，再以随机 corrector 控分布误差，另按固定点迭代给并行版本。理论的 TV、L2 score 误差、Lipschitz 与有限矩假设分别约束；顺序分步和并行轮数≠总算量、GPU 运行或生成质量。与先前 Poisson midpoint 的有噪过程为不同解法。

### [GraphSSM：时间稀疏图的状态积分](https://arxiv.org/html/2406.00943v1)

[原榜 New #455](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item455)，精确 `2406.00943v1`。§§3.1–3.3/4。用 GHiPPO 记录动态节点关系，观测间的未知变动采用混合离散化。原 graph 数据有限，传播时间、事件间隙和图更新稀疏度都变；不能将输入时标先验推广到任意不规则数据流。

### [RAG Duality：检索同时带来帮助和干扰](https://arxiv.org/html/2406.00944v1)

[原榜 New #456](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item456)，精确 `2406.00944v1`。§§2.1–2.3/3–4。在有补充资料和无资料两路分别观察答案 token 的变化，把可补证据和新干扰拆开，并用代理指标挑选。有限生成任务、检索库和模型的变量保留，模型自置信及上下文包含答案均不足以当独立正确性。

### [Luna：在多上下文窗聚合回答 token 的支持概率](https://arxiv.org/html/2406.00975v1)

[原榜 New #472](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item472)，精确 `2406.00975v1`。§§3.1–3.3/4–5，Figures 3–4。每窗保完整问题与答案，用 NLI 初模预测各回答 token 的支持概率，再对同一 token 取跨窗最大 support，例级取各 token 支持的最小值（式 3–5）；与先对各窗直接判整段是否幻觉不同。分散证据有时仍需联合推理；主要生成/标注模型、阈值与少量人审及独立标签分开，不由概率或作者云成本估算认证真值、质量或净成本。

### [GPST：语音语义与声学码按不同时钟预测](https://arxiv.org/html/2406.00976v1)

[原榜 New #473](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item473)，精确 `2406.00976v1`。§§3.1–3.2/4。较慢全局模型先出语义序列，局部 Transformer 读上下文解声学码，把长期语义一致、实际码本细节与解码次数分开。作者的延迟与任务得分限 encoder、码率和样本，不赋予超出受测模型的实时流式合同。

### [Dragonfly：全局粗图与局部高分辨 patch](https://arxiv.org/html/2406.00977v1)

[原榜 New #474](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item474)，精确 `2406.00977v1`。§§3.1–3.2/4.1–4.2。以缩放后图片确定候选 patch，据注意分数选择补高分辨率局部输入，受 vision token 预算检查通用视觉任务表现。单取图文设计，不使用医疗实验结果。patch 选择错时既不能保证完整覆盖，也不保证总 token 操作净省。

### [ADE-HGNN：按注意差异决定图聚合路径](https://arxiv.org/html/2406.00988v1)

[原榜 New #482](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item482)，精确 `2406.00988v1`。§§3–5。异构图 meta-path 显著程度决定数据访问和聚合执行策略，近似分支与原分支分别核正确性。图规模、数据和硬件／仿真按原配置，以端到端采图和预处理费约束性能。

### [Δ-DiT：按去噪阶段缓存不同块的变化](https://arxiv.org/html/2406.01125v1)

[原榜 New #551](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item551)，精确 `2406.01125v1`。§§4.1–4.3/5。缓存当前 block 输出与输入差量，不同去噪阶段利用前后层负责细节/语义的差异切换缓存目标。保 A100、有限 COCO 样本和任务指标，缓存间隔与块身份共同变，单次试验不证明任意分辨率、视频或 SLO。

### [Dimba：扩散骨干的注意层与 Mamba 层共存](https://arxiv.org/html/2406.01159v1)

[原榜 New #571](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item571)，精确 `2406.01159v1`。§§3.1–3.3/4。混合全局 Self-Attention 和 Mamba 路径，保文本条件、配置规模和高分辨率生成验证。模型、训练、数据及观测切片变动分列，不由层结构签一般扩散模型加速。

### [MultiMax：分开压低尾分数和保留高权位置](https://arxiv.org/html/2406.01189v1)

[原榜 New #584](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item584)，精确 `2406.01189v1`。§§3.2/4.1–4.4/5。指数归一前用两边斜率改变低 logit 尾部和高 logit 间的差距，作者指标的 multi-modality 表示多个高权分数位置。其 Pareto 改善在给定定义与假设下，有限图像、语言、翻译分开看；逐元素变换不证稀疏 kernel 跳过计算或真实输入语义模式。

### [GeminiFusion：同时对应的像素位置给模态融合](https://arxiv.org/html/2406.01210v1)

[原榜 New #595](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item595)，精确 `2406.01210v1`。§§3.1–3.3/4。比较换通道、跨位置 cross-attention 与固定位置的两模态交换，增强位置对应表示；对齐假设和非同步、遮挡条件另核，局部计算节省与 benchmark segmentation 质量分别计。

### [LayerNorm：归一化可打破线性投影的类间不变量](https://arxiv.org/html/2406.01255v1)

[原榜 New #612](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item612)，精确 `2406.01255v1`。§§3.1–3.2/4、定理和构造。先给纯线性映射的不变量下界，再让 LayerNorm 对不同输入的尺度随样本改变，从而打破有限分类任务的约束；网络宽度/输入有可构造条件，不表示普通 transformer 前馈可任意不断替换或同训练代价。

### [Human Generalization：使用方期待与模型行为的距离](https://arxiv.org/html/2406.01382v1)

[原榜 New #672](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item672)，精确 `2406.01382v1`。§§3–5。通过人对同一任务结局的可泛化判断建立期待，并用模型实际迁移评价两者差。只读受测人群、问题采样和二元反馈条件；共同任务相关性不充当校准或误差必然因果。

### [Conformal TTA：目标无标签时选择不确定度尺度](https://arxiv.org/html/2406.01416v1)

[原榜 New #685](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item685)，精确 `2406.01416v1`。§§3–4/5。先建立可解释分数和原校准，再在无标签目标分布上调整测试时估计和缩放。保原作者 shift 和 coverage/set size 两项量尺；目标可标签回测也不让任意分布失配满足有限样本保证。

### [Info Bottleneck RAG：过滤上下文还要保答案信息](https://arxiv.org/html/2406.01549v1)

[原榜 New #746](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item746)，精确 `2406.01549v1`。§§3.2–3.3/4。将压缩上下文同时作为少保冗余和多保答案信号的优化，区分手工/监督滤器、包含答证的候选及受控数据。相关分数不等语义支持，滤器计算、召回缺失与下游生成成本分开。

### [LoFiT：定位注意头和训练编辑向量分两阶段](https://arxiv.org/html/2406.01563v1)

[原榜 New #753](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item753)，精确 `2406.01563v1`。§§3–5.3。先在冻结 LLM 上学各头选择，再在局部子集训练表示干预，用 task-specific/跨任务与粒度消融寻找可迁移边界。原任务或 LoRA 选择比较不能支持通用解释、因果充分或部署中的事实性。

### [Helix：把异构层放置的最大流用于请求调度](https://arxiv.org/html/2406.01566v1)

[原榜 New #754](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item754)，精确 `2406.01566v1`。§§3.2–3.3/4.1–4.2/5.2–5.8，Figures 2–4/9–11。实测设备和合法传输换成 token/s；MILP 选连续层段及可连接关系，运行按计划 max-flow 出边做 IWRR，另滤预计高水位节点。单 24 节点 A100/L4/T4 原型用裁剪的 Azure trace，跨集群和更多类型 42 节点是仿真。求解、实测画像、未算层及手持 KV 预算分别计，平均 TPOT 不包含任意在线期限或故障恢复。 在 Ch56 的连续层段路由段后保留这条放置/流量分责。

### [Discrete Guidance：用条件比重新定跳转率](https://arxiv.org/html/2406.01572v1)

[原榜 New #756](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item756)，精确 `2406.01572v1`。§§3–4.1/6。定义 CTMC 跳转率与条件概率比的修正，区分类似 classifier guidance 和 CFG 的离散分支；精确取决于 score/预测器和所有相邻状态，近似展开减重复估计但依赖局部规则。只读离散图像/合成实证，不用生物或性质数据；原条件分布与有限算法效率分开。现有 Ch24 Doob 变换段覆盖比率、support 和正规化。

### [SpatialRGPT：显式区域和深度读口](https://arxiv.org/html/2406.01584v1)

[原榜 New #763](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item763)，精确 `2406.01584v1`。§§3.1–3.4/4。用单视图估深度和区域给合成空间关系标签，架构给区域 token 及可选深度 adapter，以受控空间 QA 对比读口。图推断的尺度、遮挡和错误会传递到标签；作者 benchmark 不提供真实三维重建或自动物理控制依据。

### [ManiCM：少步动作生成需保闭环成本](https://arxiv.org/html/2406.01586v1)

[原榜 New #764](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item764)，精确 `2406.01586v1`。§§3.1–3.3/4。用 consistency distillation 让普通模拟及良性台架的 diffusion policy 以较少迭代计算动作，明确教师、动作段和 planner 执行的时间不同。只读受测固定设备和常规操控，不由动作延迟推实际安全、早期可达或通用实时。

### [Edge of Stability：分解 Hessian 的逐层 Jacobian 项](https://arxiv.org/html/2406.00127v1)

[原榜 Cross #779](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item779)，精确 `2406.00127v1`。§§2.1–2.2/3–5、Figures 1–3 和 Tables 1–2。分解 Hessian 为 Jacobian/Gauss–Newton 及梯度相关项，作者用 exponential Euler 和双精度近似梯度流，以免跑入固定步长的不稳定区再观测曲率。6 层 512 宽 ELU 的 CIFAR/SST 等普通任务中，结合层间 Jacobian 对齐读 top curvature 及幂律斜率；不能从连续流诊断推任意离散 optimizer 的收敛或因果充分。

### [SAMformer v3：补独立基础模型对照](https://arxiv.org/html/2402.10198v3)

[原榜 Replacement #1174](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item1174)，精确 `2402.10198v3`。对读[前版 2402.10198v2](https://arxiv.org/html/2402.10198v2)。v2 已有通道注意力、SAM、TSMixer 及统计对照。v3 §3.3/Table 2 新增 MOIRAI 在电力、交通和天气多变量预测数据上的对照，基线分 zero-shot 与预训练见过数据组；各地平线、平均 MSE 和模型训练方式分开，不能以不同预训练人口证明某层单因收益。

### [U-DiT v2：增 512² 图像与等 FLOPs 对照](https://arxiv.org/html/2405.02730v2)

[原榜 Replacement #1342](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item1342)，精确 `2405.02730v2`。对读[前版 2405.02730v1](https://arxiv.org/html/2405.02730v1)。v1 已有 U 形压缩、采样及 256² 的选择。v2 §4/Table 5 新增 ImageNet 512²、400K 同配方 U-DiT-B 和 DiT-XL/2 对照，FID/GFLOPs 和 precision/recall 均单列；原降采样器消融已在 v1，表重编号不重新采。不是独立在线墙钟或任意文本生成结论。

### [μLO：学习式优化器随层宽分配更新尺度](https://arxiv.org/html/2406.00153v1)

[原榜 New #87](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item87)，精确 `2406.00153v1`。§§3.2/4.1、命题 1、式 3 与图 1–4。将初始化、输出层前激活和隐藏层更新分别缩放，测试窄网学习的优化器跨宽度和图像尺寸使用。命题 1 的简化首步不能外推全程，1000 步内展开之外的结果随任务和变体而变。配套比较元训练、模型内步数和验证效果，再决定是否比重调基线省总成本。仅报告原 MLP 图像对照。

### [多校准：协变量与概念变化需要不同分组](https://arxiv.org/html/2406.00661v1)

[原榜 New #333](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item333)，精确 `2406.00661v1`。§§2.2/3/4，定理 2.3、4.3。协变量变动下，源域的多组校准能否控制目标风险取决于组函数能否覆盖规定的密度变化。概念变化时须比较标签与输入的联合分组，并另查组的可得性和跨域不变性。作者也给出只套联合校准的输出风险可能较高的例子。对新域中标签含义变化和分组信号不足，仍须独立验证。仅报告。

### [定量测量知识编辑后未编辑任务的能力](https://arxiv.org/html/2406.01436v1)

[原榜 New #699](https://web.archive.org/web/20240604031404id_/https://arxiv.org/list/cs/new#item699)，精确 `2406.01436v1`。§§4.1–4.2、表 3 与图 4。固定 GPT-J 与所列编辑方法，在知识编辑次数区间内分别测预先规定的关系转移、局部保持和未被编辑的普通语言/知识任务。已有转移得分不直接回答一般能力是否保持。用相同编辑负荷和评测任务分别核对，结果限作者模型与工作点。仅报告。

## 5. 缺口与下一步

- 以下本窗终态保留项均限已验入口。历史缺项为 OpenAI、Anthropic、Meta 的当日 News 原目录、Z.ai 和 MiniMax 旧技术目录、Seed 漏页。Seed-TTS 当日两个已证公开项目 Push 只改图注与标题，首公开需要早一对象的公开部署记录。GLM-4-9B 的当日对象需要明确当窗对外开放的证据，后日正式资料留后窗。NVIDIA RTX Video SDK 待当窗可下载的具体版本或原快照。
- Git REST 普通 core 限额复位后，17 个具名请求全部恢复。目录和日期保留项不用于正面证据、Books 或无遗漏断言。RAFT 教程的早期作者对象需当窗公开事件或作者同期原稿，原 PR 初开在后窗。用户继续停止腾讯混元，未访问此源与停控的 Google OpenReview。
- 候选使用已确认版本，目录的余量、统计及盲区见 [来源记录](../_sources/daily-20240605/SOURCE_EVIDENCE.md)。有具体权威原件只重开对应条目或日期。

## 6. 复核

复核者：/root（独立于本日报作者）
结论：通过

- 检查 06-04 同日两个原榜的实际范围，771 New、94 Cross、719 Replacement，共 1,584 个唯一编号。其为主题查漏入口。核开放的日级目录、分支及分页停点，区分公开事件与对象时钟，覆盖第 3 节全部 57 项与第 4 节逐一配对的证据，核优先纠错、来源重复和版本差额。独立定点增补 New #87、#333、#699 已回读精确 v1，分别保留首步与完整训练的差异、风险界所依约束、固定 GPT-J 评测范围。其余明确排除项按来源、主题和理由抽检，含 New #3、#61、#79、#83、#174、#225、#273、#275、#346、#440、#707，Cross #793，Replacement #1005、#1013、#1050、#1060、#1167、#1290、#1402、#1415、#1439、#1447、#1476、#1478、#1484、#1541、#1575，以及 Google、Seed、Z.ai 和文心各自的异质事件；未复读宽榜其余明确范围外条目。已隔离原目录与发布时钟限制。
- 回查 Ch56 `INFER-SCHEDULING` 的 `SF-2024-ARXIV-2406-01566` 实际已存段，保留原件 §§3.2–3.3、4.1–4.2 及 Figs. 2–4 的放置、路由与 KV 估计边界；仅增加一段，before `47f107354d93` 至保存时 `5b213c9040f6`，索引 `7e4a2e05d961` 保持。未复现实验。
- V3 格式、Markdown 引用与本地链接、候选配对、工作树及暂存区 whitespace 检查通过。
