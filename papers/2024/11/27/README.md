# Daily Research — 2024-11-27

**规范：** V3
**窗口：** 2024-11-26 ～ 2024-11-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:37:28+08:00

## 1. 结论

当日最有跨层价值的进展不是单项速度数字，而是三条设计边界：离线 LLM serving 可以联合优化前缀局部性和算力/显存带宽的互补；自回归视频扩散的历史 KV 只有在训练和执行都把干净前缀与当前去噪时间分离时才可以跨步直接读；VQ 的码使用集中和编码器输出本身失去可分性是两类故障。三条分别进入 Ch56、Ch24、Ch23。Anthropic 首次开放 MCP 规范建立了能力协商与调用接口；它不为单次工具执行作业务授权，Ch83 已有此区分。

按本窗查阅的题摘和事件去重，共 68 个候选家族：54 个 arXiv v1、13 个在窗重要修订、1 个官方协议公开事件。完成 50 个标准与 18 个深入证据审阅，3 处 Books 正文已写入并完成独立写后回看。其余仅报告或已有覆盖。没有运行模型、机器人、SDK 或复现 benchmark；固定源范围、来源暂停项与独立报告复核见 §2、§5、§6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官网 RSS](https://openai.com/news/rss.xml)的 2024-11-25 至 27；RSS 相邻 11-21 与 12 月条目跨过本窗，检查官网日期搜索首屏。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与[原公告](https://www.anthropic.com/news/model-context-protocol)链出的冻结规格、原库公开事件。同期[新闻档](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news)的公告 `publishedOn` 落北京 11-25；本窗采用可证的原库与规范证据，不重复计公告。 | 已检查 | 新闻字段不是原库上线时刻；非周级 release 扫描。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 和 [Google Research Publications](https://research.google/pubs/) 本窗语言模型/评价/系统定向查询，原稿合并 arXiv:2411.15387、2411.16679；其他 Google 材料按同一主题约束。 | 受阻 | 用户暂停的一条 Google/OpenReview 记录不处理；其他独立路径已查。 |
| SRC-META-AI | [Meta / FAIR Research](https://ai.meta.com/research/) 与 2024-11-25 至 27 模型训练、多模态及系统发布的域内定向结果；相邻 FAIR 发布不挪日。 | 已检查 | 无 |
| SRC-QWEN | [官网 RSS](https://qwenlm.github.io/blog/index.xml) 2024-11 切片，11-15 与 11-28 两个相邻刊期。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官网 Research/News](https://www.deepseek.com/) 对 R1、V3、训练推理关键词定向，11-20 Lite-Preview、12-26 V3 为窗外，不写当日事件。 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi 平台](https://platform.kimi.com/blog) 与 [2024 发布记录](https://platform.moonshot.cn/posts/changelog)，11-04 至 12-02 条目间无本窗模型事件；[官方 GitHub](https://github.com/MoonshotAI) 定向核 11-25/26。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 依用户暂停，未查官网研究目录、官方仓库及不可分材料。 | 受阻 | 仅用户恢复时定点重开，不用镜像或其他来源恢复。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[旧官方组织](https://github.com/THUDM)与[发布说明](https://docs.z.ai/release-notes/new-released)到公开可见的 GLM 历史路由及定向搜索首屏。 | 受阻 | 未得到完整 2024-11-26 官方研究/发布目录边界，不能称零命中。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)同站 2024 英语 API type=1 起始页有 19 项、越过本窗即止；type=2 技术博客页 0 和页 20 到底。11-26 DiG ID 245 同核为 [2405.18428v1](https://arxiv.org/abs/2405.18428v1)，仅目录事件。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [官方 ERNIE Blog](https://ernie.baidu.com/blog/zh/) 与官方 [千帆发布日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)的 11-25/26/27 三行；26 日只有预置模型/版本详情的现有 SDK 查询绑定。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo 初次公开仓](https://github.com/XiaomiMiMo/MiMo) 公开时间线始于 2025-04，无 2024-11 窗时对应研究源。 | 不适用 | 无 |
| SRC-MINIMAX | [官方英语 Blog](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)和 [MiniMax-AI](https://github.com/MiniMax-AI) 本窗模型/多模态/训练定向结果。 | 受阻 | 未取得跨本窗的 2024 官方技术目录，不把现行站未命中当零。 |
| SRC-ARXIV | [同期 arXiv cs 官方列表的 Memento](https://web.archive.org/web/20241126042103id_/https://arxiv.org/list/cs/new)及[当期日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：完整单页的 new、cross、replacement，12 个分类×本项目主题；只对相应题摘/变更推进，详见[来源回执](../_sources/daily-20241127/DISCOVERY.md)。 | 已检查 | 无 |
| SRC-OPENREVIEW | 按需，只用 [OpenReview 搜索 API](https://api2.openreview.net/notes/search)与公开稿定点核同核、everyone、odate，按条目末页/首批返回停止；不扫 ICLR 全场。 | 受阻 | 指定暂停条目不恢复；部分 forum/搜索限流，只影响具体早稿信号的确认，不当零命中。 |
| 表外：[MCP 冻结规范](https://modelcontextprotocol.io/specification/2024-11-05) | 由 Anthropic 公告触发。冻结本、[原库名的 GitHub 公共事件小时分片](https://data.gharchive.org/2024-11-25-16.json.gz)和 [npm registry](https://registry.npmjs.org/@modelcontextprotocol%2fsdk)分开核验，不做周级扫描。 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Model Context Protocol — 2024-11-05 首发规范](https://modelcontextprotocol.io/specification/2024-11-05) | 2024-11-26 | 工具/数据适配各自实现 → 公共发现、协商和调用合同 → 将接入协议与业务授权分责。 3+3+3=9 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83：Lifecycle 与 Version Contract](../../../../books/part-07-agent/83-mcp.md#lifecycle-与-version-contract) |
| [DiffServe: Efficiently Serving Text-to-Image Diffusion Models with Query-Aware Model Scaling](https://arxiv.org/html/2411.15381v1) | 2024-11-26 | 固定单模型不能随难度/流量选点 → 质量判别和资源联动配置 → 将级联阈值与 SLO 调度联合选择。 2+2+2=6 | 标准完成 | 仅报告：FID 与流量回放限定的级联 working point。 |
| [Less is More: Optimizing Function Calling for LLM Execution on Edge Devices](https://arxiv.org/html/2411.15399v1) | 2024-11-26 | 固定全工具目录挤占端侧预算 → 调用前按查询筛目录 → 同看候选召回、端侧执行与能耗。 2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MCP` [Ch83：Selective discovery 与 catalog](../../../../books/part-07-agent/83-mcp.md) |
| [Communication-Efficient Sparsely-Activated Model Training via Sequence Migration and Token Condensation](https://arxiv.org/html/2411.15419v1) | 2024-11-26 | 固定序列位置让专家跨卡拉 token → 迁移序列并合并近似 token → 比较专家并行、通信和训练等价性。 2+2+2=6 | 标准完成 | 仅报告：测试床支持特定绑定，近似凝缩不是普遍无损。 |
| [Hiding Communication Cost in Distributed LLM Training via Micro-batch Co-execution](https://arxiv.org/html/2411.15871v1) | 2024-11-26 | 单 micro-batch 的依赖限制覆盖 → 双 strand 共执行、算子配对和模型折叠 → 同比通信余量与 activation 峰值。 2+3+2=7 | 深入完成 | 仅报告：成熟 PP owner 已讲交叠、activation lifetime 与参数提交；保双 strand 配置作为原始例证。 |
| [Anda: Unlocking Efficient LLM Inference with a Variable-Length Grouped Activation Data Format](https://arxiv.org/html/2411.15982v1) | 2024-11-26 | W-only 的浮点激活仍占搬运与乘法 → 组共享指数和可变尾数并配 bit-plane 数据路 → 用数值误差换硬件资源。 2+2+2=6 | 标准完成 | 仅报告：专用架构结果，不是商用 GPU 性能。 |
| [Ensuring Fair LLM Serving Amid Diverse Applications](https://arxiv.org/html/2411.15997v1) | 2024-11-26 | 同请求计数不代表同 service → 交互级过载限流和加权 token 调度 → 保护多次调用用户而不按固定 RPM 一刀切。 2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56：客户累计服务与前缀排序](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [BlendServe: Optimizing Offline Inference for Auto-regressive Large Models with Resource-aware Batching](https://arxiv.org/html/2411.16102v1) | 2024-11-26 | 最大前缀复用可能堆叠同种资源请求 → 资源感知 prefix tree 结合两类负荷 → 单序列 locality 和批次带宽/算力一并选择。 2+3+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56：Decode Batch 的 Critical Path 还取决于 Prefix Length](../../../../books/part-05-inference-system/56-inference-scheduling.md#decode-batch-的-critical-path-还取决于-prefix-length) |
| [MixPE: Quantization and Hardware Co-design for Efficient LLM Inference](https://arxiv.org/html/2411.16158v1) | 2024-11-26 | 低比特权重若逐元素去量化会吃掉算力红利 → 组内 mpGEMM 后再应用共享 scale/zero point → 将量化分组捆绑硬件累加布局。 2+2+2=6 | 标准完成 | 仅报告：现有 GPU 不因公式自动具备该数据路。 |
| [Lion Cub: Minimizing Communication Overhead in Distributed Lion](https://arxiv.org/html/2411.16462v1) | 2024-11-26 | 把 Lion 符号压成 1-bit 仍会失稳/collective 不快 → 定制聚合、平衡符号与选择性同步 momentum → 以收敛和网络共同验收。 2+2+2=6 | 标准完成 | 仅报告：其数值修改依赖 Lion 状态及网络，非通用 collective 替换。 |
| [Cautious Optimizers: Improving Training with One Line of Code](https://arxiv.org/html/2411.16085v1) | 2024-11-26 | momentum 与当前梯度方向相冲 → 只保同向坐标并重标度 → 将方向筛选与采样效率分开验证。 2+1+2=5 | 标准完成 | 仅报告：理论假设与被测预训练规模不等通用 optimizer default。 |
| [Parameter Efficient Mamba Tuning via Projector-targeted Diagonal-centric Linear Transformation](https://arxiv.org/html/2411.15224v1) | 2024-11-26 | 默认调 SSM 核心 → 模块靶点消融显示 projector 更可迁移，并以近对角映射适配 → 先找作用层再定 PEFT 形状。 2+1+2=5 | 标准完成 | 仅报告：Vim/Mamba 任务证据不足以让 SSM 不再进入靶点搜索。 |
| [IterIS: Iterative Inference-Solving Alignment for LoRA Merging](https://arxiv.org/html/2411.15231v1) | 2024-11-26 | 一次 layerwise merge 默认输入特征近似不变 → 交替推断和求解、低样本正则与任务重加权 → 把上游合并后的 feature drift 放回目标。 2+1+2=5 | 标准完成 | 仅报告：受限校准方法；不建立数据不可得时的通用 merge 保证。 |
| [Faithful Label-free Knowledge Distillation](https://arxiv.org/html/2411.15239v1) | 2024-11-26 | 任意 teacher→student 投影可丢几何 → 近等距对齐约束 → 除准确率还比较学生是否保留教师鲁棒性与 OOD 行为。 2+1+2=5 | 标准完成 | 仅报告：图像视觉教师的保真对照，非任意 latent distillation。 |
| [EfficientViM: Efficient Vision Mamba with Hidden State Mixer based State Space Duality](https://arxiv.org/html/2411.15241v1) | 2024-11-26 | 线性 token mixer 仍把大投影放在长 token 轴 → 把通道混合挪到较短 hidden-state 轴 → 要同时看 FLOPs、带宽和视觉质量。 2+1+2=5 | 标准完成 | 仅报告：轻量视觉状态空间的条件实例，不改语言 Attention 主线路径。 |
| [Reward Fine-Tuning Two-Step Diffusion Models via Learning Differentiable Latent-Space Surrogate Reward](https://arxiv.org/html/2411.15247v1) | 2024-11-26 | 两步扩散预算太短，长轨迹 RL 稀疏/退化 → 学可微 latent reward 再导引两步模型 → 选择探索与奖励代理的错误成本。 2+1+2=5 | 标准完成 | 仅报告：短步 SDXL 的代理优化边界。 |
| [Enhancing Instruction-Following Capability of Visual-Language Models by Reducing Image Redundancy](https://arxiv.org/html/2411.15453v1) | 2024-11-26 | 全量视觉输入会压过指令 → 指令遵循随删冗余改善但纯下采样损理解 → 分开压缩、抑制与理解回归。 2+1+2=5 | 标准完成 | 仅报告：局部视觉瓶颈诊断，不确立所有 MLLM 的最优稀疏率。 |
| [Towards Robust Evaluation of Unlearning in LLMs via Data Transformations](https://arxiv.org/html/2411.15477v1) | 2024-11-26 | 在原问题格式拒答不等遗忘 → 同内容异形式测 forget/retain → 审核要分知识与表述。 2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：评估结论总是相对于分布](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [ReWind: Understanding Long Videos with Instructed Learnable Memory](https://arxiv.org/html/2411.15556v1) | 2024-11-26 | 全量高分辨率视频输入超预算 → 指令条件的读—看—写记忆再回取少数帧 → 区分时序摘要与空间证据。 2+2+2=6 | 标准完成 | 仅报告：长视频模型的读写实例，不冒充可审计 Agent 长期状态。 |
| [FLD+: Data-efficient Evaluation Metric for Generative Models](https://arxiv.org/html/2411.15584v1) | 2024-11-26 | FID 的矩估计需大量样本且特征受域限制 → 流式密度的单调扰动与样本效率测试 → 选择要量的质量信号。 2+1+2=5 | 标准完成 | 仅报告：作者受限图像域的新量尺，不能和 FID 作同尺度混算。 |
| [LLaMA-MoE v2: Exploring Sparsity of LLaMA from Perspective of Mixture-of-Experts with Post-Training](https://arxiv.org/html/2411.15708v1) | 2024-11-26 | 把 dense 稀疏化通常只切 FFN → 对 attention/MLP 分别构造专家并后训练 → 重新比较哪一处可稀疏及补偿成本。 2+2+2=6 | 标准完成 | 仅报告：特定 LLaMA3 改造和训练数据，非注意专家普遍优于 FFN。 |
| [FoAR: Force-Aware Reactive Policy for Contact-Rich Robotic Manipulation](https://arxiv.org/html/2411.15753v1) | 2024-11-26 | 视觉策略看不到短时接触力 → 预测接触后调整高频力/力矩与视觉融合 → 比较反馈时钟和动作成功。 2+2+2=6 | 标准完成 | 仅报告：受限位置控制任务，非任意机器人安全合同。 |
| [From Jack of All Trades to Master of One: Specializing LLM-based Autoraters to a Test Set](https://arxiv.org/html/2411.15387v1) | 2024-11-26 | 通用 judge 对固定测试集浪费历史评分 → 用已评分的同源候选作 ICL → 选择 judge 时显式检查标注权限与 test-set reuse。 2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：模型比较先固定候选池、适配程序](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失) |
| [Automatic Evaluation for Text-to-image Generation: Task-decomposed Framework, Distilled Training, and Meta-evaluation Benchmark](https://arxiv.org/html/2411.15488v1) | 2024-11-26 | 让小模型直接模仿大 evaluator 的总分信号弱 → 拆子任务再训练解释与打分 → judge 也要独立 meta-eval。 2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：从目标到证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标到证据而不是从指标到目标) |
| [Sample- and Parameter-Efficient Auto-Regressive Image Models](https://arxiv.org/html/2411.15648v1) | 2024-11-26 | 逐 patch 像素预测易花容量拟合高频细节 → block-causal mask 并共同预测下一块 → 分开验训练预算与冻结特征迁移。 2+1+2=5 | 标准完成 | 仅报告：该实现的预训练/探针组合，非所有 AR 生成器的容量规律。 |
| [Improving Next Tokens via Second-Last Predictions with Generate and Refine](https://arxiv.org/html/2411.15661v1) | 2024-11-26 | 标准 AR 不能用右侧信息修订前 token → 学第二末 token 预测及 generate-then-refine → 单步准确率和闭环质量要拆开。 2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24：AR 的提交顺序与可修订性](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [ScalingNote: Scaling up Retrievers with Large Language Models for Real-World Dense Retrieval](https://arxiv.org/html/2411.15766v1) | 2024-11-26 | 双塔一起放大损查询时延 → 先放大教师两轴再只蒸馏线上 query tower → 评估离线 doc 表征/在线计算分账。 2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76：Retriever 与索引](../../../../books/part-07-agent/76-rag.md) |
| [LLMs Do Not Think Step-by-step In Implicit Reasoning](https://arxiv.org/html/2411.15862v1) | 2024-11-26 | 从最终答对直接推隐式逐步 → 层级 probe 与同算式微扰 → 需要不同的可观测条件才能归原因。 2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8：行为与机制的证据边界](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) |
| [Generative Context Distillation](https://arxiv.org/html/2411.15927v1) | 2024-11-26 | 固定长提示每次重付 prefill → 同时模仿行为及生成提示/理由，并做代理角色构造数据 → 稳定规则可不用经每请求重送。 2+2+2=6 | 标准完成 | 仅报告：把策略写进权重不改变实时权限、工具状态和提示更新责任。 |
| [VideoOrion: Tokenizing Object Dynamics in Videos](https://arxiv.org/html/2411.16156v1) | 2024-11-26 | 帧降采样/无结构聚合会丢对象轨迹 → 将检测、分割和跟踪映射到对象 token → 以可引用对象为补充表示。 2+2+2=6 | 标准完成 | 仅报告：在受测视频上显式表示对象，不代表跟踪对象恒等真实身份。 |
| [Image Generation Diversity Issues and How to Tame Them](https://arxiv.org/html/2411.16171v1) | 2024-11-26 | 高画质不表示分布覆盖 → 从生成样本检索真实样本并给出覆盖校准 → 分开报告画质、真实覆盖及特征器误差。 2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：人类参照与两样本距离只在明确量尺内可比](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人类参照与两样本距离只在明确量尺内可比) |
| [SALOVA: Segment-Augmented Long Video Assistant for Targeted Retrieval and Routing in Long-Form Video Analysis](https://arxiv.org/html/2411.16173v1) | 2024-11-26 | 长视频把全部帧装进 prompt 不可行 → 片段级监督和用户查询路由 → 先定位再以更多视觉 token 细读。 2+2+2=6 | 标准完成 | 仅报告：体现视频专有 routing/数据接口，不替代一般检索或长期记忆章。 |
| [MH-MoE: Multi-Head Mixture-of-Experts](https://arxiv.org/html/2411.16205v1) | 2024-11-26 | 在先 multi-head 路由重排专家输入 → 用新实现固定参数量及名义 FLOP 做对照 → 把架构增益与增加模型容量分开评估。 2+1+2=5 | 标准完成 | 仅报告：受测稀疏架构的质量对照，不等实际 expert-parallel wallclock。 |
| [CATP-LLM: Empowering Large Language Models for Cost-Aware Tool Planning](https://arxiv.org/html/2411.16313v1) | 2024-11-26 | 工具 plan 只按功能排序会串行独立调用 → 显式多分支依赖语言加成本感知训练 → 按关键路径与结果共同验收。 2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79：计划、依赖与执行分权](../../../../books/part-07-agent/79-planning.md) |
| [One Diffusion to Generate Them All](https://arxiv.org/html/2411.16318v1) | 2024-11-26 | 不同方向的条件合成和视觉预测依赖专用架构 → 用各帧不同噪声水平表明哪些已知/待求 → 分开选择 frame-slot 契约与各任务验收。 2+2+2=6 | 标准完成 | 仅报告：统一输入输出形状不统一语义、逆问题精度或真实世界状态。 |
| [Preference Optimization for Reasoning with Pseudo Feedback](https://arxiv.org/html/2411.16345v1) | 2024-11-26 | 验证标注昂贵 → 将多测试用例的满足程度转为 preference pairs → 单纯答案一致性和过程证据不再混用。 2+2+2=6 | 标准完成 | 仅报告：伪测试约束质量依赖模型/用例，不是独立真值。 |
| [Ca2-VDM: Efficient Autoregressive Video Diffusion Model with Causal Generation and Cache Sharing](https://arxiv.org/html/2411.16375v1) | 2024-11-26 | 传统 AR diffusion 每 clip 重算条件帧，逐步缓存又占显存 → 因果特征与固定 clean timestep → 让生成与 cache 生命周期共同设计。 2+3+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24：视频 AR 可以分离帧内精确路由与跨帧记忆](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆) |
| [O1 Replication Journey — Part 2: Surpassing O1-preview through Simple Distillation, Big Progress or Bitter Lesson?](https://arxiv.org/html/2411.16489v1) | 2024-11-26 | 仅榜单追平无法识别原训练机制 → 蒸馏长思维链的直接 SFT 可得相近/更高特定分数 → 复现报告应区分重训机制与从教师抽取数据。 2+2+2=6 | 标准完成 | 仅报告：给定数学样本/测试/预算的反例，不认定复现 O1。 |
| [AtomR: Atomic Operator-Empowered Large Language Models for Heterogeneous Knowledge Reasoning](https://arxiv.org/html/2411.16495v1) | 2024-11-26 | 线性串接 RAG 的分子问题难在异构源统一执行 → 以 Search/Relate/Filter 原子算子和树计划 → 分开处理查证接口及最终回答。 2+2+2=6 | 标准完成 | 仅报告：知识问答的操作组合不承担可信源或任意查询正确性。 |
| [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/html/2411.16537v1) | 2024-11-26 | 同一相对位置依视角而变 → 分 ego/object 等参照系造 2D/3D 训练数据 → 空间预测需保坐标与消费者。 2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26：感知、坐标与真实控制闭环](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Transformers are Deep Optimizers: Provable In-Context Learning for Deep Model Training](https://arxiv.org/html/2411.16549v1) | 2024-11-26 | ICL 常只证明浅模型更新 → 构造可近似多层 ReLU 网络多步 GD 的 Transformer → 分开存在性与真实预训练会学到这算法。 2+1+2=5 | 标准完成 | 仅报告：显式构造和受控数值验证，不是语言模型隐式内部训练的一般证据。 |
| [Representation Collapsing Problems in Vector Quantization](https://arxiv.org/html/2411.16550v1) | 2024-11-26 | 码少用未必只有码本失效 → 对照量化前可分性和码指派 → 分开修上游 encoder、初始化与 code 更新。 2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23：离散表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离散表示) |
| [Enhancing LLM Reasoning via Critique Models with Test-Time and Training-Time Supervision](https://arxiv.org/html/2411.16579v1) | 2024-11-26 | actor 自评噪声限制 self-correction → 外部 step-level critique 插入推理或自训练 → 对验谁给反馈、增加多少推理费。 2+2+2=6 | 标准完成 | 仅报告：数学题上受限的 critic 监督，不能把长 critique 作可验证证明。 |
| [Inference-Time Policy Steering through Human Interactions](https://arxiv.org/html/2411.16627v1) | 2024-11-26 | 直接覆盖机器人动作会越过政策训练支持 → 人反馈对生成采样重加权 → 同时验证意图、碰撞与分布移位。 2+2+2=6 | 标准完成 | 仅报告：受有界机器人任务验证，不能推出部署或安全动作承诺。 |
| [Self-Generated Critiques Boost Reward Modeling for Language Models](https://arxiv.org/html/2411.16646v1) | 2024-11-26 | 仅标量 reward 容易忽视偏好理由 → 过滤自产 critiques 后联合拟合文本与标量 → 在独立偏好数据上检验 critique 是否有用。 2+1+2=5 | 标准完成 | 仅报告：作者偏好/批注联合监督，不把解释当模型真实决策归因。 |
| [Do Large Language Models Perform Latent Multi-Hop Reasoning without Exploiting Shortcuts?](https://arxiv.org/html/2411.16679v1) | 2024-11-26 | 多跳答对可能是共现/频率捷径 → SOCRATES 剔除近似共现及可猜项，按桥类型比较 → 只对通过控制的任务说 latent composability。 2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：从成功层次定位失败](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从成功层次定位输入接口与证明失败) |
| [Factorized Visual Tokenization and Generation](https://arxiv.org/html/2411.16681v1) | 2024-11-26 | 直接扩同一 VQ 词表难训练 → 并列子码本与去相关、表征监督 → 以组合、冗余及生成预测难度权衡码率。 2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23：量化单位、预测符号与实际码费](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#量化单位预测符号与实际码费) |
| [Text Embedding is Not All You Need: Attention Control for Text-to-Image Semantic Alignment with Text Self-Attention Maps](https://arxiv.org/html/2411.15236v1) | 2024-11-26 | 只传文本 embedding 会混同对象与属性 → 从文本 self-attention 提取关系约束图文 cross-attention → 区分语言关联与视觉位置绑定。 2+1+2=5 | 标准完成 | 仅报告：基于注意代理的采样修正，不作因果语义证明。 |
| [AnyText2: Visual Text Generation and Editing With Customizable Attributes](https://arxiv.org/html/2411.15245v1) | 2024-11-26 | 语义 prompt 难逐行控制字形、字体和颜色 → 拆条件、共享写入特征并插 attentions → 渲染正确性和图像融合分验。 2+1+2=5 | 标准完成 | 仅报告：具名渲染器和语料下的条件接口，不改既有多模态载荷/识别 owner。 |
| [ICT: Image-Object Cross-Level Trusted Intervention for Mitigating Object Hallucination in Large Vision-Language Models](https://arxiv.org/html/2411.15268v1) | 2024-11-26 | 全局减语言先验也会伤有益语言 → 分全图证据和对象层信号约束 → 对照 hallucination、caption 保真与代价。 2+1+2=5 | 标准完成 | 仅报告：这类干预的输入/对象召回错误非已解。 |
| [Gradient-Free Classifier Guidance for Diffusion Model Sampling](https://arxiv.org/html/2411.15393v1) | 2024-11-26 | 经典 classifier guidance 的每步梯度贵 → 用 classifier 推断决定当步参考类别/力度 → 比较类精准、画质及多样性。 2+1+2=5 | 标准完成 | 仅报告：有分类器及可比采样预算的受限分支。 |
| [Lifelong Knowledge Editing for Vision Language Models with Low-Rank Mixture-of-Experts](https://arxiv.org/html/2411.15432v1) | 2024-11-26 | 持续直接写入共享参数会干扰既有知识 → 低秩编辑专家与视觉先筛/文本后路由 → 分开创建、命中和多编辑组合。 2+2+2=6 | 标准完成 | 仅报告：受限 VLM 编辑记忆，不等已解决版本、撤销或越权。 |
| [Nimbus: Secure and Efficient Two-Party Inference for Transformers](https://arxiv.org/html/2411.15707v1) | 2024-11-26 | 安全 Transformer 推理在线线性乘和非线性近似均贵 → 利用固定权重和数据分布降低两类开销 → 比端到端代价与精度。 2+2+2=6 | 标准完成 | 仅报告：两方威胁模型与受测网络配置，不是全面部署认证。 |
| [PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making](https://arxiv.org/html/2411.15998v1) | 2024-11-26 | 让 LLM 直接选动作无法利用显式模拟 → 拆分部分可观测游戏的世界模型并交给 MCTS → 验症状来自 proposal、模型分量还是搜索。 2+2+2=6 | 标准完成 | 仅报告：规则游戏的结构化模拟不证明已学习真实物理动力学。 |
| [ZoomEye: Enhancing Multimodal LLMs with Human-Like Zooming Capabilities through Tree-Based Image Exploration](https://arxiv.org/html/2411.16044v1) | 2024-11-26 | 全图缩到 encoder 尺度丢小目标 → 多轮局部树搜索和坐标回引 → 高分辨率证据不必全量进上下文。 2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23：按未决 Claim 主动补充 Observation](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定表示之后可以按未决-claim-主动补充-observation) |
| [KOALA: Empirical Lessons Toward Memory-Efficient and Fast Diffusion Models for Text-to-Image Synthesis（3 版）](https://arxiv.org/html/2312.04005v3) | 2024-11-26 | 重要修订，结构知识蒸馏叠加 PCM step distillation 的条件对照；不重复评分。 | 深入完成 | 仅报告：该蒸馏组合的版本证据。 |
| [Beyond Answers: Transferring Reasoning Capabilities to Smaller LLMs Using Multi-Teacher Knowledge Distillation（3 版）](https://arxiv.org/html/2402.04616v3) | 2024-11-26 | 重要修订，把多教师、ICL 示例与 teacher forcing 拆作消融；不重复评分。 | 深入完成 | 仅报告：归因补证，不把该套配方定成训练合同。 |
| [ZigMa: A DiT-style Zigzag Mamba Diffusion Model（3 版）](https://arxiv.org/html/2403.13802v3) | 2024-11-26 | 重要修订，扫描的空间连续性、有效范围及视频 scan 新对照；不重复评分。 | 深入完成 | 仅报告：替代状态空间扫描的版本对照。 |
| [Graph neural networks with configuration cross-attention for tensor compilers（2 版）](https://arxiv.org/html/2405.16623v2) | 2024-11-26 | 重要修订，新增布局组合评估与模型消融，明确跨配置读出角色；不重复评分。 | 深入完成 | 仅报告：特定 TPU 布局图排序证据。 |
| [Enhancing Large Vision Language Models with Self-Training on Image Comprehension（2 版）](https://arxiv.org/html/2405.19716v2) | 2024-11-26 | 重要修订，反馈提示的差异成为自训效果的可检验条件；不重复评分。 | 深入完成 | 仅报告：自训版本中 prompt 扰动的局部对照。 |
| [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents（3 版）](https://arxiv.org/html/2406.13352v3) | 2024-11-26 | 重要修订，Llama 实现纠错、travel suite 更新使防御评价的被测系统/人口不能和旧版混用；不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66：合法完成、输出合规与授权边界不能相互代签](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) |
| [Analog In-Memory Computing Attention Mechanism for Fast and Energy-Efficient Large Language Models（2 版）](https://arxiv.org/html/2409.19315v2) | 2024-11-26 | 重要修订，补 analog full-head 映射、微调与测量方法，允许区分模型误差与电路模拟；不重复评分。 | 深入完成 | 仅报告：有用的模拟/精度边界，不改 GPU 运行时判断。 |
| [StepTool: A Step-grained Reinforcement Learning Framework for Tool Learning in LLMs（2 版）](https://arxiv.org/html/2410.07745v2) | 2024-11-26 | 重要修订，新增 pass@k 与轨迹长度证据区分推高首样本概率和发现新策略；不重复评分。 | 深入完成 | 仅报告：该版新诊断，不把 RL reward 等同成功与权限。 |
| [Zeroth-Order Fine-Tuning of LLMs in Random Subspaces（2 版）](https://arxiv.org/html/2410.08989v2) | 2024-11-26 | 重要修订，新增任务/预算/全参或 PEFT 对照，说明低秩 ZO 的条件；不重复评分。 | 深入完成 | 仅报告：受测模型的实验条件扩展。 |
| [Benchmarking Vision Language Model Unlearning via Fictitious Facial Identity Dataset（2 版）](https://arxiv.org/html/2411.03554v2) | 2024-11-26 | 重要修订，新增 utility—forget quality 曲线，固定评估阈值不再当通用结论；不重复评分。 | 深入完成 | 仅报告：版本中新的校准维度，不证明真实遗忘。 |
| [VidComposition: Can MLLMs Analyze Compositions in Compiled Videos?（3 版）](https://arxiv.org/html/2411.10979v3) | 2024-11-26 | 重要修订，增加输入帧数对照与选项分布诊断，帧越多不自动越准；不重复评分。 | 深入完成 | 仅报告：版本新增输入构念的对照。 |
| [LaVin-DiT: Large Vision Diffusion Transformer（2 版）](https://arxiv.org/html/2411.11505v2) | 2024-11-26 | 重要修订，补 3D RoPE/算法流程与多任务配置；加入有固定条件的延迟比较；不重复评分。 | 深入完成 | 仅报告：精确 v2 的 implementation/评估增量。 |
| [FLAME: Frozen Large Language Models Enable Data-Efficient Language-Image Pre-training（2 版）](https://arxiv.org/html/2411.11927v2) | 2024-11-26 | 重要修订，补长文本检索、组合与扩展消融，界定 frozen language tower 迁移；不重复评分。 | 深入完成 | 仅报告：版本追加的迁移/规模证据。 |

## 4. 证据与知识整合

### [Model Context Protocol — 2024-11-05 首发规范](https://modelcontextprotocol.io/specification/2024-11-05)

[Anthropic 原公告](https://www.anthropic.com/news/model-context-protocol)列出开放规范、SDK、Claude Desktop 本地支持及参考 servers。冻结版 [Lifecycle](https://modelcontextprotocol.io/specification/2024-11-05/basic/lifecycle)规定初始化协商 protocolVersion、能力和实现信息，Client 发送 `notifications/initialized` 后转入操作；[Transports](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports)是 stdio 与 HTTP/SSE，不是后来 Streamable HTTP；[Tools](https://modelcontextprotocol.io/specification/2024-11-05/server/tools)的 schema/发现与调用同样不是针对下一次动作的授权。Ch83 已分别讲解协商、接口、身份/权限与 workflow 状态，不复写。只验证契约和本窗公开见证，没有运行 SDK 或验证任意服务互操作。

### [DiffServe: Efficiently Serving Text-to-Image Diffusion Models with Query-Aware Model Scaling](https://arxiv.org/html/2411.15381v1)

v1 §3、§4 与 Fig. 5–8：不是见 prompt 就静态换模型，轻模型先生成，判别器评估并触发重做；分配器再调阈值、GPU 分配及 batch。相对 Clipper 轻/重/静态变体，A100 测试床及回放的 FID/违例取舍支持联合控制，较昂贵图片二次生成和分布外判别都计入；整体 FID 不能担保某次单图质量，不能拿离线模拟当另一部署 SLA。

### [Less is More: Optimizing Function Calling for LLM Execution on Edge Devices](https://arxiv.org/html/2411.15399v1)

v1 实验 §IV、Tables I–II 与 BFCL/GeoEngine 对照用 Llama3.1-8B 量化变体、部分在 Jetson AGX Orin；筛掉大部分无关工具后，长度、成功率及时间可能同时改善。需为工具漏召回留全量或安全降级；候选缩小不是真实 action 授权。Ch83 已讲清全量目录和选择性发现的成本/回退，本稿不推广端侧速度/功耗。

### [Communication-Efficient Sparsely-Activated Model Training via Sequence Migration and Token Condensation](https://arxiv.org/html/2411.15419v1)

Luffy v1 设计与 Fig. 8：按预计 token pull 移动序列而非复制专家，另以相似 token 减少通信，但迁移会影响 attention 的负载/填充，condensation 需另测质量；不能将两项合称无损。作者以 16×V100 的 MoE-BERT 与 expert-transfer/原实现比较同配置平均迭代时间；该口径不等任意 decoder MoE 的训练到底墙时。

### [Hiding Communication Cost in Distributed LLM Training via Micro-batch Co-execution](https://arxiv.org/html/2411.15871v1)

v1 §3–4、Fig. 4–6：预先测算子成对可重叠性，按各 strand 自身依赖插 barrier 将前向/反向配对；W 形 PP 使两者共驻一份模型状态，不复制优化器。前向增加与反向释放并非全局可任意抵销，仍要验峰值、依赖与重排成本。§6 的 64 A40/A800 上相对 Megatron-LM 与既有重叠变体的吞吐改善依 Llama/GPT/Phi、并行映射和互联；强互联 H100 的收益余量较小。现有 [Ch38：1F1B 与 interleaving](../../../../books/part-04-training-system/38-pipeline-parallel.md#1f1b缩短-activation-lifetime)已明确 activation 生存期、算子/通信与更新边界，有限 profile 不另立知识段。

### [Anda: Unlocking Efficient LLM Inference with a Variable-Length Grouped Activation Data Format](https://arxiv.org/html/2411.15982v1)

v1 §III–V、Table I：共享指数减少元信息，模块搜索尾数长度，按 bit-plane 存放并由 bit-serial 单元消费。OPT/LLaMA 系列的精度允许量与 FP-INT GEMM 的延迟/能耗设计评估是两层证据；GPU-like 基线和自定义压缩/数据路不等独立生产 GPU 的端到端 SLO。

### [Ensuring Fair LLM Serving Amid Diverse Applications](https://arxiv.org/html/2411.15997v1)

v1 §3–5、Fig. 6–9：34 个应用一天的 Copilot trace 概括了 token 量及调用数异质性，OIT 只在过载时按 interaction 考虑，WSC 分别累计加权 input/output，而不是次数公平。回放中观察到较少无意义工作、吞吐/TTFT 改变，不签已在生产部署或跨应用权重最优；Ch56 已分开累计额度、KV/准入与请求排序。

### [BlendServe: Optimizing Offline Inference for Auto-regressive Large Models with Resource-aware Batching](https://arxiv.org/html/2411.16102v1)

v1 §2.3、§3.2–3.4、§5：将共享前缀和叶子请求保留在树内，量化子树算力/访存比并近似从两端选择互补子树，不是随机混合或把 cache 命中当唯一指标。§5 单 A100 80GB 的 Llama-3.1-8B synthetic mix 比较 NanoFlow-DFS/Balanced、vLLM 与 SGLang；OpenVid/WildChat 长度被调整，一部分额外形态是模拟，预测、树构建和显存仍有成本。Ch56 新段只保离线自由度、双资源和 prefix locality，线上 deadline/fairness 与高峰驻留由原策略处理。

### [MixPE: Quantization and Hardware Co-design for Efficient LLM Inference](https://arxiv.org/html/2411.16158v1)

v1 §3.2、§4、Fig. 3–7：同组量化参数使缩放/零点修正可出内循环，组间不能共用；专用 shift/add PE 与 systolic 布局改变代价。作者分别做 W4A8、W4A16 硬件评估和量化模型评估，主要是作者硬件建模，不等实片、普通 GPU kernel 或服务吞吐。

### [Lion Cub: Minimizing Communication Overhead in Distributed Lion](https://arxiv.org/html/2411.16462v1)

v1 §4–7 与 Fig. 3、10、12 将通信实现、零分量表示和 momentum 方差分开；1-bit 对零值的特殊处理可改变方向，从而出现 spike，层级选择性同步也不等原 Lion 逐步完全相同。作者在 GPT/OpenWebText 与多个节点互联/批次测迭代和验证损失，较大 batch 或更快链路会缩小通信收益；没有运行实现。

### [Cautious Optimizers: Improving Training with One Line of Code](https://arxiv.org/html/2411.16085v1)

v1 §2.2、Alg. 1、Fig. 1：门控的是动量方向与梯度同符号的坐标，不是减小全局学习率；连续动力系统的 Hamiltonian/Lyapunov 结论与离散 AdamW/Lion 工程更新要分开。§3.2–3.3 对 Llama 和 MAE 比训练损失/样本，在 1B 上的样本效率量不能改写为任意卡墙钟，更不能一般保证离散更新更快。

### [Parameter Efficient Mamba Tuning via Projector-targeted Diagonal-centric Linear Transformation](https://arxiv.org/html/2411.15224v1)

v1 §4.1–4.3、§5.5/Tables 1–2/Fig. 2：Projector 并非直接全量 fine-tune，而是学作用在预训练投影之上的近对角变换；分组件实验与近对角分析是两份证据。SUN、Winogrande 和其他视觉/语言任务结果不证明任意导入 Mamba checkpoint 或更深分支同样可用。

### [IterIS: Iterative Inference-Solving Alignment for LoRA Merging](https://arxiv.org/html/2411.15231v1)

v1 §3.2、§4.1–4.3 与 Tables 8–10：用合并后推断的特征重置层内拟合，正则与加权控制低数据下的失衡。作者在 T2I、VLM 和 LLM 的配对任务中对比简单合并/已有优化法及消融；少样本仍要具任务无标注分布，公平均权不证明可逆合并或多任务都提升。

### [Faithful Label-free Knowledge Distillation](https://arxiv.org/html/2411.15239v1)

TinTeM v1 §3、§4–5 先训练近正交 teacher 投影，再让 student 匹配其表示；对应不同维数，不能原样保留 teacher 所有方向。ImageNet probe、Pascal VOC 与 OpenOOD 分开计量，比仅看分类总分更接近保真；迁移到生成 tokenizer 或语言教师仍未证。

### [EfficientViM: Efficient Vision Mamba with Hidden State Mixer based State Space Duality](https://arxiv.org/html/2411.15241v1)

v1 §3.1、Figs. 2–4、§4.1/4.3：HSM-SSD 把昂贵投影置于短 state，上层再融合多阶段状态，并单看 memory-bound 开销；ImageNet-1k 与速度/分辨率对照给本紧凑视觉模型类的折中。少 FLOPs 不抵消 state bandwidth 瓶颈，不外推语言 decode。

### [Reward Fine-Tuning Two-Step Diffusion Models via Learning Differentiable Latent-Space Surrogate Reward](https://arxiv.org/html/2411.15247v1)

LaSRO v1 §4–5、§6.1–6.3：逐步 RL 与两步探索不足分别比较，冻结/复用已训扩散表征拟合目标 reward，再通过 surrogate gradient 对两步模型微调。作者比较 PPO/DPO 等在图像质量、属性/对齐的组合；代理学习和 replay 都有费用，特定 reward 的改善不证人类偏好/分布保持。

### [Enhancing Instruction-Following Capability of Visual-Language Models by Reducing Image Redundancy](https://arxiv.org/html/2411.15453v1)

v1 Tables 1–3 将 LLaVA 空间下采样、VMTC 视觉聚合与 CMAI 跨模态注意抑制区分；指令分数虽提高，单纯降采样损 GQA，被测 VQA/指令任务共同约束有效点。无需重训的变更仍可能删证据，不能由更少视觉 token 保全部阅读和定位。

### [Towards Robust Evaluation of Unlearning in LLMs via Data Transformations](https://arxiv.org/html/2411.15477v1)

v1 §4–5、Figs. 2–3、Tables 3–4 比较 TOFU 的基础、微调和遗忘变体，包括 Llama2-7B、Phi-1.5，以及保持集对照。变化后的成绩说明固定格式未形成强遗忘证据，不能证明真删除或任意私有事实均可/不可恢复；这里只采用防御评估构念，不复制操作细节。

### [ReWind: Understanding Long Videos with Instructed Learnable Memory](https://arxiv.org/html/2411.15556v1)

v1 §3.2–3.4、§4、Tables 7–9：压缩写入会丢细节，以记忆指引选择高清帧而非只交摘要。MovieChat-1K/Charades-STA 的 VQA 与 temporal grounding 比均匀选帧、记忆大小等，输出并不证明所有关键帧存活；回取和上游特征提取仍付费。

### [FLD+: Data-efficient Evaluation Metric for Generative Models](https://arxiv.org/html/2411.15584v1)

v1 §2–4、Fig. 4–6 与 §4.4 以可训练 flow/低维 latent 对照 FID，实测不同噪声、遮挡、采样步和样本数的趋势。单调在受测失真上成立，不等语义、人类偏好或跨域天然校准；重新拟合和特征选择决定比较可否。

### [LLaMA-MoE v2: Exploring Sparsity of LLaMA from Perspective of Mixture-of-Experts with Post-Training](https://arxiv.org/html/2411.15708v1)

v1 §3.1–3.3、§5.1–5.5、Fig. 4、Table 1 分别比较 attention 及 MLP 的稀疏度，配后训练阶段修补。所给任务的能力恢复与活跃参数变化不等总 FLOPs、KV 或设备吞吐的提升，也不把会话训练数据影响写成 routing 本身。

### [FoAR: Force-Aware Reactive Policy for Contact-Rich Robotic Manipulation](https://arxiv.org/html/2411.15753v1)

v1 方法/Predictor 消融与 Tables I–IV：在 wiping/peeling 等闭合任务中比较视觉、简易 force-token、预测进入/接触状态与扰动。力传感并不自动证明约束满足；机器人、传感频率、场景及动作范围变化都要重验，未运行实机。

### [From Jack of All Trades to Master of One: Specializing LLM-based Autoraters to a Test Set](https://arxiv.org/html/2411.15387v1)

v1 §4.1–4.3 和 Tables 11–14 在 WMT’23/’24 比 Specialist AutoMQM、随机/不同源示例及 XCOMET，用字符级错误 F1 等度量；收益来自允许访问同测试集历史评分的设置，不是未见源句的模型泛化。比较新系统时需冻结历史评分可见范围；Ch66 已要求固定适配程序、候选池和独立参照。

### [Automatic Evaluation for Text-to-image Generation: Task-decomposed Framework, Distilled Training, and Meta-evaluation Benchmark](https://arxiv.org/html/2411.15488v1)

v1 Fig. 4 和方法/对照：在 SD1.5、SDXL、SD3 生成的样本上教 7B MiniCPM-V 看外观、实体/属性与关系，再对人工 meta-eval 比相关性而非拿 teacher 标签自证。可支持固定样本的评分一致，不能把相关系数变成绝对尺度、可替代人评或所有新生成器泛化。

### [Sample- and Parameter-Efficient Auto-Regressive Image Models](https://arxiv.org/html/2411.15648v1)

v1 Fig. 2–3：块内可共同读取、块间仍沿 raster 因果；将当前块的 decoder 表示合并，MLP 预测下一块的像素值。Tables 3–4 的 frozen-trunk/linear/attentive probe 与 AIM/iGPT 比较受模型、预算和读出差异约束，不能当完整图像生成的等质量时延保证。

### [Improving Next Tokens via Second-Last Predictions with Generate and Refine](https://arxiv.org/html/2411.15661v1)

v1 Alg. 1、Figs. 1–2 与 GPT-2 三种规模/三个语料对照：可用后续 token 的第二末位置单步准确率更高，不等生成时用自产、可错右证据就能稳定获益。Refine 另付模型调用且会改已提出 token，已有 AR commit/重算权衡覆盖，不能当 teacher-forced 得分可迁移。

### [ScalingNote: Scaling up Retrievers with Large Language Models for Real-World Dense Retrieval](https://arxiv.org/html/2411.15766v1)

v1 §3.2–3.5、§4.3/4.6、Figs. 1–2：离线保大模型 document tower，线上学生在相同向量空间拟合大 query tower；工业语料的 QPS/AUC 对照是作者特定模型和硬件，索引更新/向量对齐仍付费。Ch76 已把文档索引离线与查询在线的状态/代价分开。

### [LLMs Do Not Think Step-by-step In Implicit Reasoning](https://arxiv.org/html/2411.15862v1)

v1 §2.1–2.3、Table 1：在 3/5 步受控算术、Qwen2.5-72B-Instruct 等用隐藏状态预测中间结果并扰动格式，显式 CoT 与隐式路径反应不同。未检出不是证明没有内部信息，探针能力和构造范围有限；标题的普遍否定不采。

### [Generative Context Distillation](https://arxiv.org/html/2411.15927v1)

v1 方法及 OS 交互/浏览与 Web Shopping 对照：生成训练样本使用模拟环境角色，联合任务不是直接缓存真实 prompt KV。稳定提示才能摊销训练；环境漂移、每次用户输入及权限变更仍要重新供上下文或回退原提示。只采用数据流与 eval 边界，不把模拟当真实执行效果。

### [VideoOrion: Tokenizing Object Dynamics in Videos](https://arxiv.org/html/2411.16156v1)

v1 对象支路、Tables 2 和 4 比同规模 video-LLM 与数据预算匹配的 VideoLLaMA2，保留普通视频支以覆盖对象线索之外信息。对象 token 便于 referring，但检测/追踪、边帧采样和跨镜头身份错误仍进入推理，需计处理成本。

### [Image Generation Diversity Issues and How to Tame Them](https://arxiv.org/html/2411.16171v1)

v1 §3–4、Fig. 7/10 与表 4：IRS 用有限生成样本取回真实邻居，以 coupon-collector 关系校准抽样，作者观察不同特征器大量不一致。特定 ImageNet/FFHQ 与特征器下覆盖上限不能当真实图像语义全域，质量改善和分布 coverage 是不同目标。

### [SALOVA: Segment-Augmented Long Video Assistant for Targeted Retrieval and Routing in Long-Form Video Analysis](https://arxiv.org/html/2411.16173v1)

v1 §3.1–3.2、§4.1–4.2、Fig. 2 与 §5.3：SceneWalk 管片段级描述，ST-connector 与 segment router 形成 FocusFast，视频 QA 和组件对照检验相关片段。切镜阈值和错误匹配会丢跨段事件；准备数据与路由开销不等在线总体时延。

### [MH-MoE: Multi-Head Mixture-of-Experts](https://arxiv.org/html/2411.16205v1)

[_Multi-Head Mixture-of-Experts_ 的四月原稿](https://arxiv.org/abs/2404.15045)已公开拆 token、分头路由与重组，不算十一月首次提出。此处采用有不同原件与署名的后继研究增量：v1 §2.1–2.3、Tables 1–2 用实现调整把参数及名义计算与 vanilla/fine-grained MoE 配平，另区分有无 shared expert，一比特结果是兼容性例证。仍须检验 token/head 拆分对 dispatch、all-to-all、对齐和负载的影响，不能从名义 FLOP 等推出相同延迟。

### [CATP-LLM: Empowering Large Language Models for Cost-Aware Tool Planning](https://arxiv.org/html/2411.16313v1)

v1 §3.1、§5.2–5.3、Figs. 2–3 以 OpenCATP 和 Llama2-7B 对 sequential/non-sequential 与 baseline 比例，planner 只提出合法拓扑。真实延迟可能有拥塞、配额和超时；并行关系不能替资源/授权/side effect 的当场安全判定，Ch79 已区分可执行依赖、预算与调度归属。

### [One Diffusion to Generate Them All](https://arxiv.org/html/2411.16318v1)

v1 方法与多任务结果将深度、姿态、相机等与 RGB 写成图像序列，各槽按任务赋噪声；同一网络可反向估计深度等，而并非求数学上的图像生成逆函数。相比专用系统比较需要固定单任务数据预算、分辨率及测量口径；多任务竞争和 artifact 成本仍存在。

### [Preference Optimization for Reasoning with Pseudo Feedback](https://arxiv.org/html/2411.16345v1)

v1 §3.2、§4.1–4.6 对外部模型或自一致性产生的多用例比较、控制测试量，数学同代码结果各用原 evaluator。伪测试与答案可能共享偏差，MATH/LiveCodeBench 上的效用不证明对所有困难或域外任务有效；同资源需计候选生成、测试及 DPO 全成本。

### [Ca2-VDM: Efficient Autoregressive Video Diffusion Model with Causal Generation and Cache Sharing](https://arxiv.org/html/2411.16375v1)

v1 §3.2–3.3/Figs. 3–4：训练时前缀不加噪、用 t=0 embedding，历史不读后续 noisy frames；每块去噪完成后额外 clean forward 写一次 history。用 bounded temporal queue 和 cyclic TPE，空间前缀也有限，不能贴到未改双向 DiT 就等价。§4.2–4.3 比补空间前缀及历史长度，单 A100 80 帧 256×256、100 步的作者时间并非同配全视频服务保证，§5 仍有长时外观漂移。Ch24 已在读口与 recurrent commit 之间加这条条件化分支。

### [O1 Replication Journey — Part 2: Surpassing O1-preview through Simple Distillation, Big Progress or Bitter Lesson?](https://arxiv.org/html/2411.16489v1)

v1 Fig. 3、Tables 1–2：以 O1 系生成/改写数据做 SFT，报告 AIME2024、MATH500 和其他泛化项。比较有指明的推理预算和数据条件，不能排除老师/数据污染、评测方差及训练算法不同。相对某榜的超过不是 OpenAI 内部 RL 机制获得证据。

### [AtomR: Atomic Operator-Empowered Large Language Models for Heterogeneous Knowledge Reasoning](https://arxiv.org/html/2411.16495v1)

v1 对照 Table 1 的三算子映射、单源/多源结果与 BlendQA 构造；统一动作空间让优化针对结构化与文本源，但执行结果、数据权限和 final answer 支撑仍须独立校验。样本/来源重叠限制分数，非图查询等价证明。

### [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/html/2411.16537v1)

v1 §3.1–3.2、§4.3 和 Table 9：配对室内扫描与图像，改变空间参照和数据量，在空间理解及有界实机任务对照。能预测落点或关系不等可安全自主执行；传感误差、坐标绑定、控制器仍应验收，Ch26 已单列此交接。

### [Transformers are Deep Optimizers: Provable In-Context Learning for Deep Model Training](https://arxiv.org/html/2411.16549v1)

v1 §3.1–3.3 以预定的模型描述处理 in-context 数据，并按深度和 GD 步数构造自注意力/FFN；深度开销随二者增长。合成 3/4/6 层实验与 softmax 扩展仅验证该章节的构造点，不能推出所有预训 Transformer、混杂 tasks 也会学到同样机制。

### [Representation Collapsing Problems in Vector Quantization](https://arxiv.org/html/2411.16550v1)

v1 §3.1–3.2、Figs. 3–6：synthetic mixture 中初始化太集中时，仍可分的 encoder 输出也可能缺良好候选；改小 encoder 产生的是量化前表示本身混在一起。CIFAR-10 缩窄 encoder 的重建退步并没有证明唯一因果，更不等覆盖下游生成。Ch23 已在原 codebook collapse 和码费之间补两个观察信号、适用回退。

### [Enhancing LLM Reasoning via Critique Models with Test-Time and Training-Time Supervision](https://arxiv.org/html/2411.16579v1)

v1 §3–6、Figs. 2–4 区分构造错误轨迹、过滤 critic 反馈与修订、以及将 critic 加进 actor 数据生成。比较 test-time iterative refinement 与训练后的多方案支持该配置，不代表更快、更独立或通用。应保相同采样预算和无 critic 对照，评分器近似也会选择偏差。

### [Inference-Time Policy Steering through Human Interactions](https://arxiv.org/html/2411.16627v1)

v1 Tables I–II 与真实厨房任务：以人类 sketch/交互作为条件，比较 deterministic/stochastic 策略、无引导和空间/任务 alignment；高 alignment 与约束/碰撞会有反向变化。在不同环境仍要保实际控制器安全边界，本文作者未运行机器人。

### [Self-Generated Critiques Boost Reward Modeling for Language Models](https://arxiv.org/html/2411.16646v1)

Critic-RM v1 Fig. 1、§4.2–4.6：以候选 critique 和标签一致性过滤，RewardBench/CrossEval 对比标量模型与 judge，另测去步骤后的变化。过滤来源并非额外独立人工证据，评分类改善不能作全部任务或不易 exploitation 的保证。

### [Do Large Language Models Perform Latent Multi-Hop Reasoning without Exploiting Shortcuts?](https://arxiv.org/html/2411.16679v1)

v1 §4–6、Figs. 7–9 把 two-hop 正确率与两条 single-hop 均可答才进入的 composability 分母分开，另对 CoT 和桥实体类别；不同国家/年份桥结果不共用一个普遍结论。只有可检查训练语料的模型能做直接共现检查，其他借公共语料代理，不能声称不存在任何捷径或以 probe 证明唯一内部算法。

### [Factorized Visual Tokenization and Generation](https://arxiv.org/html/2411.16681v1)

v1 §3.2、§4.2–4.4 比单码本、factorized codebook 及附加 CLIP/DINO 特征约束，报告重建与 downstream AR generator 分别发生的变化。理论组合数不是实用容量，多个子码本或语义教师混入后不能只归因于 lookup 变短。Ch23 已区别并列分组/残差、组合码费和消费责任。

### [Text Embedding is Not All You Need: Attention Control for Text-to-Image Semantic Alignment with Text Self-Attention Maps](https://arxiv.org/html/2411.15236v1)

v1 §4.1、Figs. 1–5 及绑定对照显示 SD1.5 相近文本嵌入可能对应不合适的跨注意空间重叠，附加优化交叉关联可改善受测 prompt。图上注意共现仍非对象存在真值，梯度和多轮推断要计成本，换模型及词语关系要重验。

### [AnyText2: Visual Text Generation and Editing With Customizable Attributes](https://arxiv.org/html/2411.15245v1)

v1 Fig. 2、§实验与 Table 1 用 WriteNet/AttnX 注入预训 T2I、文本属性各编码。Wukong/LAION 的 OCR 与图像质量被分别评估，训练集/模型规模在不同系统间不同；速度提升不能仅归一模块，区域选择、字体可得与长期版式不保证。

### [ICT: Image-Object Cross-Level Trusted Intervention for Mitigating Object Hallucination in Large Vision-Language Models](https://arxiv.org/html/2411.15268v1)

v1 §4.1–4.2、§5–6：图像级与对象级分开，在多种 VLM 与 hallucination 评价比对照，包括 Fig. 8 质例和推理时延。视觉证据/置信度是代理，漏检测或非对象类型事实可使它失效；不能由局部下降推出无幻觉。

### [Gradient-Free Classifier Guidance for Diffusion Model Sampling](https://arxiv.org/html/2411.15393v1)

v1 Fig. 2、Table 1、§8 把参考标签选择和 CFG/ATG 可组合性分开；作者在 ImageNet/EDM2、等规模样本上比较 FDDINOv2、分类 precision，并做 classifier/seed 变化。无外部梯度不等没有额外前向，类判别正确不代表任意文本绑定和人评获益。

### [Lifelong Knowledge Editing for Vision Language Models with Low-Rank Mixture-of-Experts](https://arxiv.org/html/2411.15432v1)

v1 §4.1–4.3、Tables 5–6 的 BLIP2/LLaVA/MiniGPT 与 E-VQA/VLKEB 比直接或训练型编辑，观察 locality/generalization。对象先筛一旦漏检，文本软路由无法补回，长期专家驻留和授权均需另外验收。

### [Nimbus: Secure and Efficient Two-Party Inference for Transformers](https://arxiv.org/html/2411.15707v1)

v1 §2.1、§3–5：线性层重排在线/离线工作，非线性用分布感知的低阶近似与环转换；比较同威胁与精度要求下的效率/通信。模型更换可能破坏近似支持，离线预处理、网络和真实部署防护需另账；本文仅评述保护边界。

### [PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making](https://arxiv.org/html/2411.15998v1)

v1 Fig. 1、Tables 1–3 与 ground-truth world model、LLM-as-policy、人类比较；仅两种有界游戏，规则来自给定文本。能在模拟器内计划不等模拟与真实观测一致，错误信念/对手随机性和搜索成本会被放大。

### [ZoomEye: Enhancing Multimodal LLMs with Human-Like Zooming Capabilities through Tree-Based Image Exploration](https://arxiv.org/html/2411.16044v1)

v1 Fig. 2/3/6、§4 对比基础 VLM 与树上 zoom in/out、AnyRes 变体。测试表明受测高分辨率 questions 可改善，但搜索至少增加部分调用，crop 可能丢总体关系或放大错误区域；需要保存原图坐标与全图回退，和 Ch23 主动补观察的验证边界一致。

### [KOALA: Empirical Lessons Toward Memory-Efficient and Fast Diffusion Models for Text-to-Image Synthesis（3 版）](https://arxiv.org/html/2312.04005v3)

v3 PCM 协同小节与 Fig. 20 增加在 1024² 的 PCM-SDXL / PCM-KOALA 对照，原 v2 的 SDXL 结构移植不能直接回答叠加低步数的问题。结构缩减与采样蒸馏各自负责，不由定性对照推出任意压缩形状及步数的独立贡献。 对比的在先版本：[2312.04005v2](https://arxiv.org/html/2312.04005v2)。

### [Beyond Answers: Transferring Reasoning Capabilities to Smaller LLMs Using Multi-Teacher Knowledge Distillation（3 版）](https://arxiv.org/html/2402.04616v3)

v3 Table 2 增加完整 TinyLLM 与逐个删 ICL、teacher forcing、教师组件的比较；不能拿整体相对精度只归多个教师。数据集、模型大小和被选教师是比较条件，原路线和训练数据仍限制迁移。 对比的在先版本：[2402.04616v2](https://arxiv.org/html/2402.04616v2)。

### [ZigMa: A DiT-style Zigzag Mamba Diffusion Model（3 版）](https://arxiv.org/html/2403.13802v3)

v3 Spatial Continuity / New Result / Fig. 14 与多数据 ablation 把 zigzag 与打断连续性的 sweep 及 Hilbert 等分开，观察模型和分辨率下 scan path 的作用。仍有 zigzag orientation、位置编码和实验域等共同条件；不能将某 family 的胜出写成二维/token 排序定律。 对比的在先版本：[2403.13802v2](https://arxiv.org/html/2403.13802v2)。

### [Graph neural networks with configuration cross-attention for tensor compilers（2 版）](https://arxiv.org/html/2405.16623v2)

v2 TpuGraphs details / Experimental results / Ablation Study 给四类 layout collection、配置组合与比较，说明从互相独立评分转向跨 config 交互的证据取决竞争分布及数据集；不等缩短实际编译或推广到任意算子图。 对比的在先版本：[2405.16623v1](https://arxiv.org/html/2405.16623v1)。

### [Enhancing Large Vision Language Models with Self-Training on Image Comprehension（2 版）](https://arxiv.org/html/2405.19716v2)

v2 Supplement 的 Prompt Quality、Table 9 与 MSCOCO/其他子集的对比把普通、hallucination 和 curated prompts 分开，实际表用 DaR prompting 而非所有 DPO 训练重跑；可据此约束数据生成接口，不能直接归因整个自训改进。 对比的在先版本：[2405.19716v1](https://arxiv.org/html/2405.19716v1)。

### [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents（3 版）](https://arxiv.org/html/2406.13352v3)

arXiv 的 [版本说明](https://arxiv.org/abs/2406.13352v3)明示 Llama 实现 bug 与 travel suite 更新。v3 §4.1、App. B/C 及 Tables 3–5 需用 v3 的被测 agent 和 task suit，benign utility 与面对不可信外部数据的防御评价分开；两处变化不能从聚合表里单独归因。只采用评价版本分责，不给攻击内容；亦不以单工具环境结果签一般 Agent 安全。 对比的在先版本：[2406.13352v2](https://arxiv.org/html/2406.13352v2)。

### [Analog In-Memory Computing Attention Mechanism for Fast and Energy-Efficient Large Language Models（2 版）](https://arxiv.org/html/2409.19315v2)

v2 Figs. 3–5、Methods 中 full-head tiling、硬件约束映射与非线性适配、Table 1 将 circuit simulation、GPU 部分测量及下游词预测分开。估算面积、模拟延迟/能耗、实体实测和 GPT-2 等任务精度不是同半径证据，不把数字当芯片/服务保证。 对比的在先版本：[2409.19315v1](https://arxiv.org/html/2409.19315v1)。

### [StepTool: A Step-grained Reinforcement Learning Framework for Tool Learning in LLMs（2 版）](https://arxiv.org/html/2410.07745v2)

v2 Table 3 对 CoT 下每题 8 条轨迹比 pass@k，Table 5 分子集比工具步骤数。均值长度和成功率并不证明更好探索；v2 的 prior reweighting 解释有采样和评测上限，算完整 tool/重试成本并保受权执行接口。 对比的在先版本：[2410.07745v1](https://arxiv.org/html/2410.07745v1)。

### [Zeroth-Order Fine-Tuning of LLMs in Random Subspaces（2 版）](https://arxiv.org/html/2410.08989v2)

v2 Results under Different Experimental Settings 与 Tables 12–15 给 OPT/Llama2/Mistral 等、任务及验证选点、矩阵 reshape/seed/批大小对照。结果支持部分超参下减少搜索方向开销；不同最佳点及全参/PEFT scope 不能直接拼准确率或时延，真实显存/时间要另验。 对比的在先版本：[2410.08989v1](https://arxiv.org/html/2410.08989v1)。

### [Benchmarking Vision Language Model Unlearning via Fictitious Facial Identity Dataset（2 版）](https://arxiv.org/html/2411.03554v2)

v2 Fig. 4 对 LLaVA-Phi-3-mini 展示 model utility 与经变换归一的 EM/MIA 复合遗忘质量之间的曲线。曲线依权重、归一范围和合成身份；拒答、保留能力、隐私风险是不同变量，不还原任何个人身份或训练数据。 对比的在先版本：[2411.03554v1](https://arxiv.org/html/2411.03554v1)。

### [VidComposition: Can MLLMs Analyze Compositions in Compiled Videos?（3 版）](https://arxiv.org/html/2411.10979v3)

v3 Fig. 12/14 及附录同任务定义对 LongVA/LongVILA 等不同采样帧数、选项偏差和子任务分层；更多帧的稳定/波动不证明普遍无收益，小模型选项偏置另查。它给同一 benchmark 的读入/评估条件，不能由榜单判模型必具组合推理。 对比的在先版本：[2411.10979v2](https://arxiv.org/html/2411.10979v2)。

### [LaVin-DiT: Large Vision Diffusion Transformer（2 版）](https://arxiv.org/html/2411.11505v2)

v2 Supplement 的 Some Technical Details、Algorithm Flows、Architecture/Experimental Settings 及延迟表使 8 对输入目标、A100-80G 等固定 context 有可比性；不把不同功能/采样器、任务准确率和时间拼成一个全量等质量速率，定性应用不作实用性证明。 对比的在先版本：[2411.11505v1](https://arxiv.org/html/2411.11505v1)。

### [FLAME: Frozen Large Language Models Enable Data-Efficient Language-Image Pre-training（2 版）](https://arxiv.org/html/2411.11927v2)

v2 Supplement C 的 DCI/DOCCI、compositionality、Tables C6–C8 分视觉 backbone 和多语规模。冻结 tower 并不冻结视觉训练数据、语言 prompt 及负样本输入；收益依这些控制，不能由局部扩展推出任意语言—图像模型固定 teacher 充分。 对比的在先版本：[2411.11927v1](https://arxiv.org/html/2411.11927v1)。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或恢复授权时定点重开。

- 腾讯混元固定源及不可分材料、以及指定 Google/OpenReview `FDruZlKWUb`：用户暂停；不作为覆盖零命中、候选或 Books 证据。只有用户解除对应暂停才定点重开，不查标题或镜像。
- 智谱和 MiniMax：现行站和源内定向搜索没有可证窗口覆盖的当期目录、分页或完整历史截面；若取到 2024-11-25 至 27 的官方研究/发布目录或带身份和公开日的官方条目，只重开相应源。未把未命中当零。
- OpenReview 对个别具体早稿线索的路由返回 challenge／限流；同标题、同核且公开日期可得的项目已去重。以后有同一材料家族、公开读权限及原始 `odate` 的具体早稿，只针对单项重开；不用 `cdate` 补时间。
- 窗外：DiG 正文 2024 年 5 月公开，11-26 只是 Seed 页面归档；Anthropic MCP 公告原档与 npm SDK 1.0.0 各自落北京时间 11-25，不是本文规范仓公开日期的定时证据。已确认的 OpenReview 旧稿及在窗无机制增量事件见[来源回执](../_sources/daily-20241127/DISCOVERY.md)，不把它们当当日正面证据。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

按当日原榜和 MCP 公共事件核对 68 项身份、时间及证据归属；审阅各候选机制和处置，按原实验对照检查主要推断。首批另外复看 DHelix、BlendServe、Ca2-VDM、MCP；抽检原榜的垂域应用、复述、压缩/运行时边缘信号、早稿和替换项，不把 1,332 个原始位置当逐项全文队列。纠正总计为 50 项标准、18 项深入；局部改进不默认跨系统计分。MH-MoE 仅采用后继受控实现与实验差额，区分四月已公开的分头路由。AgentDojo 只采用测试人口/实现纠错的评价边界；指定暂停材料未检索。Ch23、Ch24、Ch56 已见实际写入与非书段作者回读，协议已有覆盖不另加书稿。V3 报告校验、42 项窗口回归和空白检查通过；外部保留项非已验证。
