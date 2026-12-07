# Daily Research — 2024-03-20

**规范：** V3
**窗口：** 2024-03-19 ～ 2024-03-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:37:28+08:00

## 1. 结论

本窗作者审阅得到 35 个候选材料家族（21 个首版研究、11 个重要修订、3 个当日工程公开事件）。FastDecode 和端侧 LLMS 分别回答两个不同问题：大块历史状态不宜每轮搬运时，可以把注意力计算交给状态所在端；多个应用要恢复暂停的请求时，更重要的是谁管理 KV、哪些片段可搬回、哪些可重算。二者都不意味着共享历史或上下文切换没有成本，也不能由作者的单项吞吐或切换时长签发整体服务 SLO。Blackwell、NIM 与 TensorRT-LLM 在同一天有三个性质不同的事件：机柜互联架构宣布、容器与服务接口说明、开发分支的实际接口变更。它们不能合并成某个当日可部署或已测量的 Blackwell 软件栈。

当窗受限的目录、日期线索和授权边界见 §5。Books 对照为具体 owner 已覆盖或仅报告，没有书稿变更。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 与官方 RSS 03-18～03-21；客户案例不作研究原发 | 已检查 | 非全量未归档声明 |
| SRC-ANTHROPIC | Research、Newsroom、官方域模型/系统近邻；Claude 3 Haiku 为 03-13 | 已检查 | 可见历史切片 |
| SRC-GOOGLE-AI | DeepMind Blog p9、Google Research 03 月近邻；ScreenAI 03-19 Blog 与 02-08 已公开稿去重 | 已检查 | 博文日期不替代论文首公开 |
| SRC-META-AI | FAIR Research、Blog p8 与 03-14 PerCo 至 03-20 SceneScript 的作者原件 | 已检查 | 日级官方标签不转换成未给的时刻 |
| SRC-QWEN | Blog p8 附近 02-04 Qwen1.5 至 03-28 Qwen1.5-MoE | 已检查 | 可见作者记录 |
| SRC-DEEPSEEK | 官网/News、API 更新、DeepSeek-VL/Math 作者家族；早期作者公开与本窗分开 | 已检查 | 现行更新不充当完整历史 |
| SRC-MOONSHOT | Kimi Blog、官方组织与 03-18/19 长窗近邻；内测事后转述不能立新事件 | 已检查 | 03-18 产品线索仅路由，不支持机制 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问指定内容、等价入口或不可分割材料 | 受阻 | 授权缺口，见 §5 |
| SRC-ZAI | 首查官方 Research，DevDay、GLM-4 与官方发布说明交叉核早期模型 | 已检查 | 不以现行录入日当首发 |
| SRC-BYTEDANCE-SEED | Research/Public Papers/作者组织；英文年度可见论文 47/52、Blog 2/31；补查 AnimateDiff-Lightning 作者树和报告 | 受阻 | 目录差额与历史公有可见性均见 §5 |
| SRC-BAIDU-ERNIE | 技术博客、作者仓库与 ERNIE 早期发布切片 | 已检查 | 早期目录非连续 |
| SRC-XIAOMI-MIMO | 官网/作者仓库/技报首版均定位 2025 | 不适用 | 目标日系列尚无可查公开入口 |
| SRC-MINIMAX | 中英研究博客、Agent Tech Blog、作者项目；04-17 abab6.5 为后置近邻 | 已检查 | 当前目录不是完整历史 |
| SRC-ARXIV | [03-19 官方 New/Cross/Replacement 三段](https://web.archive.org/web/20240320000622id_/https://arxiv.org/list/cs/new)，按十二个类别的主线主题及具体机制补检 | 已检查 | 宽榜不是逐项队列；不能代替外部首发核查 |
| SRC-TENSORRT-LLM | [#1316](https://github.com/NVIDIA/TensorRT-LLM/discussions/1316)及当窗提交，限精确接口、构建与采样/修复信号 | 已检查 | 不是 GA、所有分支或运行核验 |
| 表外：[NVIDIA GTC](https://nvidianews.nvidia.com/online-press-kit/gtc-2024-news) | 03-19 BJT keynote 中的 Blackwell/NVLink 与可定原发的 NIM；只扫相关技术原件 | 已检查 | 厂商规格/计划不作交付、性能或安全证明 |

[原始入口、查询、停止位置与筛选回执](../_sources/daily-20240320/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [训练生成器与检测器协同的文本水印](https://arxiv.org/html/2403.10553v1) | 2024-03-19 | 固定模型解码期加标记 → 联合训练模型和检测器 → 把检测质量、生成效用和检测成本一并评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配对检测器与受控生成分布，不能认证来源 |
| [用经验 Fisher 近似约束模型遗忘](https://arxiv.org/html/2403.10557v1) | 2024-03-19 | 反向梯度可能误伤保留集 → 用块对角经验 Fisher 近似调整遗忘方向 → 分开测目标删除和邻域保留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型下的遗忘—效用权衡 |
| [MYTE：把语素编入固定字节字母表](https://arxiv.org/html/2403.10691v1) | 2024-03-19 | UTF-8 让脚本带来序列长度差 → 语素预处理和多字节码点 → 区分词表大小与多语种推理负担；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 多语言中的隐藏不公平](../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平) |
| [世界状态的有向可达表示](https://arxiv.org/html/2403.10875v1) | 2024-03-19 | 对称邻近抹平方向 → 在收集策略轨迹上学有向可达性 → 子目标改由当前参考状态判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：与收集策略绑定的可达性估计 |
| [SelfIE：在同一模型内用语言读出隐藏表示](https://arxiv.org/html/2403.10949v1) | 2024-03-19 | 训练探针另付标签与训练 → 把选定 hidden 输入解释分支并用原模型读出普通环境状态 → 分开解释可读性和因果忠实性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限释义诊断，不采行为操控与安全结论 |
| [cRSSM 显式条件化可观察动力学](https://arxiv.org/html/2403.10967v1) | 2024-03-19 | 同一外观可能对应不同动力学 → 给状态推断/转移等路径同一可见 context → 先检条件可得性再用 imagined rollout；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 条件与支持域](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#条件与支持域先判定预测在回答什么) |
| [生成图像记忆的 cross-attention 诊断](https://arxiv.org/html/2403.11052v1) | 2024-03-19 | 输出相似性往往只能事后查 → 在扩散条件读取中另测注意力集中 → 将防护筛查与隐私保证分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：U-Net 受限诊断，非数据删除证明 |
| [同训练样本数比较 Prompt 与 Response 多样性](https://arxiv.org/html/2403.11124v1) | 2024-03-19 | 标注数量不能说明分配有效 → 同总 annotation 组内改 prompt 数和 responses 数 → 分开预算轴、对齐效用与文体相似；2 + 1 + 2 = 5 | 标准完成 | 仅报告：构造数据与有限算法的分配证据 |
| [证明步骤检验与 Transformer 推理捷径](https://arxiv.org/html/2403.11314v1) | 2024-03-19 | 整段证明可能与标签共享伪相关 → 逐步提出和符号检查 → 单测反相关数据与剩余搜索错误；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限命题逻辑与不同过程监督 |
| [冻结模型 VQA：Caption 与投影向量的成对对照](https://arxiv.org/html/2403.11317v1) | 2024-03-19 | 直接视觉 token 未必胜过文字瓶颈 → 共用 CLIP→Flan-T5 XL 映射分叉 → 选型同时比较 exemplar 和额外 caption 前向；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 融合边界](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#fusion在哪里让模态相遇) |
| [FastDecode：将 Decode attention 放到 CPU KV 所在处](https://arxiv.org/pdf/2403.11421v1) | 2024-03-19 | 每轮搬大历史 KV → CPU 侧算目标注意力且保留历史 → GPU 与 host 之间交换小激活并重新平衡流水线；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52 分布式切分粒度与 holder compute](../../../../books/part-05-inference-system/52-dynamo.md#分布式执行的替代分支移动哪些状态) |
| [InsCL：按指令相似度与信息代理选择 Replay](https://arxiv.org/html/2403.11435v1) | 2024-03-19 | 均匀回放不区分先前任务 → 按 Wasserstein 指令距离分配任务份额并按信息代理采样 → 检查遗忘／增益是否来自采样而非新数据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限任务序列和采样预算 |
| [增量 CLIP Adapter 与拒绝路由](https://arxiv.org/html/2403.11549v1) | 2024-03-19 | 持续添加适配损害原模型零样本能力 → 给见过任务选路由、未知样本保 frozen CLIP → 分开训练命中和部署任务识别；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 输入相关容量](../../../../books/part-04-training-system/30-lora.md#从静态-adapter-到输入相关容量与专家) |
| [Counting-Stars v1：分散多证据读出](https://arxiv.org/html/2403.11802v1) | 2024-03-19 | 一根 needle 无法测分散证据与多值误报 → 分位置插入多条可核答案并改用列举 → 用评估协议定位遗失；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 有效利用率](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出) |
| [LLMS：端侧共享模型后的 KV 上下文切换](https://arxiv.org/html/2403.11805v1) | 2024-03-19 | 应用进程重启或全量 KV 换入不适合反复唤醒 → 系统服务管理带生命周期的 KV chunk，分路压缩、IO 和重算 → 选择状态交接与恢复策略；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 可恢复分层](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#可恢复分层用搬运与重建替代永久删除) |
| [用 Meta-ICL 训练测试组合外推](https://arxiv.org/html/2403.11834v1) | 2024-03-19 | 靠固定标签记忆可能解错组合 → episode 序列顺序与标签重组 → 用含和不含支持例的配置检查组合泛化来源；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限组合数据与训练/推理分布 |
| [Larimar：可写潜变量记忆与读出范围](https://arxiv.org/html/2403.11901v1) | 2024-03-19 | 编辑底座权重可能全局扰动 → 写入可读出的 episodic memory 并以 scope 门控 → 分别核编辑、改述、邻近事实与删后行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定的模型外学习记忆，不等可审计 Agent 事实库 |
| [条件扩散：从平滑密度推 score 逼近与估计界](https://arxiv.org/html/2403.11968v1) | 2024-03-19 | 无条件估计界不说明带条件任务 → 分别逼近平滑后的密度和梯度 → 识别条件维度/覆盖及采样质量推断限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非参数分布假设下的理论结论 |
| [EnvGen：把生成模型移动到训练环境提案](https://arxiv.org/html/2403.12014v1) | 2024-03-19 | 每一步问大模型又慢又贵 → 根据小策略弱点生成 simulator 配置 → 评估训练课程而非运行时动作调用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：显式 simulator 内的自适应课程证据 |
| [RouterBench：质量—价格前沿和 oracle 差距](https://arxiv.org/html/2403.12031v1) | 2024-03-19 | 单模型或固定价格比较无法识别路由价值 → 固定请求×模型回答回放，比较可行成本质量包络 → 不把后验 oracle 当在线预测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 Routing、Placement 与 Autoscaling](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) |
| [VFusion3D：把视频扩散的多视图监督蒸馏给静态 3D 生成](https://arxiv.org/html/2403.12034v1) | 2024-03-19 | 真实 3D 训练样本欠缺 → 用已训练视频扩散再适配多视图生成作监督 → 分开训练视图一致性与实例部署几何；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态资产和合成分布的证据边界 |
| [置信度读出 v2](https://arxiv.org/html/2306.13063v2) | 2024-03-19 | 重要修订：把概率校准和错误排序的聚合选择分开，补白盒参照和相同采样数的黑盒控制；不重复评分 | 深入完成 | 仅报告：基于所测问答与预算 |
| [ICAE v3：撤下原附加适用证据](https://arxiv.org/html/2307.06945v3) | 2024-03-19 | 重要修订：明确新闻稿／方法保持不代表旧 reranking 与扩展论据仍在当前精确版本；不重复评分 | 深入完成 | 仅报告：对可引用证据边界的实质缩减 |
| [RLCD v3：把偏好信号与风格混杂分开](https://arxiv.org/html/2307.12950v3) | 2024-03-19 | 重要修订：增加持出 reward、输出长度/困惑度及部分人类偏好对比，控制对自动评判的过度解释；不重复评分 | 深入完成 | 仅报告：新评价维度和样本域 |
| [OmniQuant v3：补不对称位宽实验](https://arxiv.org/html/2308.13137v3) | 2024-03-19 | 重要修订：已有校准与裁剪保留；增加 W/A 不对称运行点，避免用同位宽评价选低比特格式；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化成本](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) |
| [OpenChat v2：对混源监督拆分诊断](https://arxiv.org/html/2309.11235v2) | 2024-03-19 | 重要修订：模型均分不分来源与标记收益 → 补类数据下采样与类型标记消融 → 限定混源训练归因；不重复评分 | 深入完成 | 仅报告：本模型/数据的诊断 |
| [BAMBOO v2：以相同长文加上下文位置和压缩对照](https://arxiv.org/html/2309.13345v2) | 2024-03-19 | 重要修订：新增原证据、整文及指令位置等读数，让长度失效可以按条件诊断；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 有效利用率](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出) |
| [LURE v2：把对象幻觉修正放回更多评价轴](https://arxiv.org/html/2310.00754v2) | 2024-03-19 | 重要修订：补更多数据与双向评价，使 caption 修复成绩不能代理其它读出；不重复评分 | 深入完成 | 仅报告：有限对象幻觉和指标协议 |
| [LLM-KICK v2：量化和 K-shot 的压缩反侧](https://arxiv.org/html/2310.01382v2) | 2024-03-19 | 重要修订：追加 W-量化与 K-shot 检查，使压缩只测知识回忆的误判更具体；不重复评分 | 深入完成 | 仅报告：任务/读出条件，非通用压缩排序 |
| [Tokenizer Choice v4：语料公平和任务性能不是同一代理](https://arxiv.org/html/2310.08754v4) | 2024-03-19 | 重要修订：把多语种 fertility/parity 与相同 footprint 的任务表现作关联诊断；不重复评分 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 多语言边界](../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平) |
| [CLEX v2：位置外推控制与新模型](https://arxiv.org/html/2310.16450v2) | 2024-03-19 | 重要修订：补 Phi-2/Mixtral 及尺度/动力学消融，比较更长输入的真实有效性；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [LoRA 表达能力 v3：层组、非均匀 rank 和尺寸前提](https://arxiv.org/html/2310.17513v3) | 2024-03-19 | 重要修订：增明确不同层/目标结构下存在性条件以及随机初始化与预训练的区分；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30 更新空间与 rank 假设](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间) |
| [Blackwell：GTC 的机柜级 NVLink 公告](https://www.youtube.com/watch?v=Y2F8yisiS6E) | 2024-03-19 | 8 GPU 域不是尺度上限 → 宣布将 72 GPU 纳入一个 NVLink scale-up 域 → 重新评估集体通信设备放置；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [NVIDIA NIM：模型打包与推理服务接口区分](https://developer.nvidia.com/blog/nvidia-nim-offers-optimized-inference-microservices-for-deploying-ai-models-at-scale/) | 2024-03-19 | 团队各自装配引擎和 HTTP 服务 → 提供容器化模型与标准调用面 → 评估接口可移植性不等底层产物可移植；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 部署产物与执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份) |
| [TensorRT-LLM 开发分支 #1316：构建、执行器与采样默认](https://github.com/NVIDIA/TensorRT-LLM/discussions/1316) | 2024-03-19 | 转换 / builder / executor 或 sampling default 被显式重切 → 迁移需同时核构建产物与请求行为而非只换 API 名；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 Build-time 与 Runtime-time](../../../../books/part-05-inference-system/49-tensorrt-llm.md#build-time-与-runtime-time) |

## 4. 证据与知识整合

### [训练生成器与检测器协同的文本水印](https://arxiv.org/html/2403.10553v1)

v1 §§3–5、8。将检测器信号移入生成模型的后训练目标，和解码期标记、只训练检测器的对照分开；C4 与对齐语料的作者设置以检测 AUC 和生成效用作两条轴。另一个模型生成文本作为非水印样本时结果依赖训练负样本，不能把分数当作者身份或公开流通内容的来源证明。联合后训练与神经检测增加成本；任务、检测人口和模型变更需重新标定。仅采良性检测/来源治理设计，不采用规避、安全保证或未见分布鲁棒性。

### [用经验 Fisher 近似约束模型遗忘](https://arxiv.org/html/2403.10557v1)

v1 §§2–5、9–10。在凸问题的 Newton 界与神经网络的块近似间划边界：经验 Fisher 不是任意 LLM 的完整 Hessian，块内统计与求逆另付成本。ARC-Easy、PIQA、MathQA、LAMBADA 实验分别比较对删除样本、持出任务和重训参考的差距；较激进 Removal 与偏效用的 Forgetting 不等价，重复删除对照主要在 GPT-Neo-125M。任务准确率和经验暴露指标不能证明全部权重已等同删数据重训，也不是可审计隐私保证。

### [MYTE：把语素编入固定字节字母表](https://arxiv.org/html/2403.10691v1)

v1 §§3–5、Limitations。用语素驱动的可逆转码缩短原始字节序列，仍使用 256 个位置的字节字母表，不是为每个形态单元增加一个词表 logit。99 个语言的 FLORES 分析比较 UTF-8、字符、SentencePiece；未见语言可共享已见脚本收益，未见脚本不保证。MyT5 与重实现 ByT5 同为 mC4 损坏 span、250k steps；以每英语信息量的码长归一比较而不直接比较不同 token 定义的 perplexity，A40 下游计时不是服务压测，语义解析切片反退。Ch11 已把字符覆盖、语言 fertility/parity、实际序列成本和任务效果分账；具体字符分配规则只作本日实例。

### [世界状态的有向可达表示](https://arxiv.org/html/2403.10875v1)

v1 §§3–7、Fig. 3/6。用前后时序的状态对与负分布训练两个非对称编码器，再按给定参考状态构造距离、抽低密度候选。五种 gridworld 的轨迹来自固定起点、均匀动作策略；步数截断、不同负分布与覆盖影响所学分数。检测到瓶颈是性质诊断，不证明已获得 action-conditioned transition、最短可执行计划或真实环境动力学。

### [SelfIE：在同一模型内用语言读出隐藏表示](https://arxiv.org/html/2403.10949v1)

v1 §§3.1–3.2、4.1–4.2、§5；只采一般 TextWorld 隐状态。原前向隐藏表示送入另一解释前向的占位点，语言形式读出不等同原模型生成答案的路径，仍依赖插入层、目标语境和模型规模。普通世界状态任务和受限对照支持可以测读出，不能把自由释义当思维原文、因果图或安全保证。

### [cRSSM 显式条件化可观察动力学](https://arxiv.org/html/2403.10967v1)

v1 §§4–5、Table 1/Appendix B/F。比较默认、隐藏和简单拼接 context 的 Dreamer；cRSSM 让已知 episode 条件参与 latent 推断、动力学及相应读出，而不要求把 context 当成 latent 去猜。CartPole 与 DMC Walker 的重力、驱动力和杆长插值/外推分开看，像素设置和训练早期存在反退。类似重建和受限策略回报不授不可观察动力学识别、物理因果效果或实机安全。Ch25 已要求标注部署可得条件、持出域和 rollout，而非凭 context 数量判泛化。

### [生成图像记忆的 cross-attention 诊断](https://arxiv.org/html/2403.11052v1)

v1 §§4–6、Table 1。作者比较预先标注的 memorization 与非 memorization 设置中 U-Net 层/时间步的 cross-attention 集中及检测指标，再比较抑制后的生成质量与相似性。单 checkpoint 的注意力不是因果归因，检出率和质量需绑定参考集合、检测门槛和误报；作者称不额外增加生成流程成本不足以证明任意服务零开销或私密原件无法再现。只采防护诊断边界。

### [同训练样本数比较 Prompt 与 Response 多样性](https://arxiv.org/html/2403.11124v1)

v1 §§3–5、Table 1 和 Fig. 2。使用现有偏好数据和额外生成扩成更长 ranking，再构造总量相同的子集，用两种算法与自动/GPT-4 评估观察响应侧收益；BLEU 分布不表现同一趋势。样本数相同不等比较次数、人工支付时间或信息质量相同；生成来源与评分协议限制外推，不采“响应越多始终更优”或线性普适定律。

### [证明步骤检验与 Transformer 推理捷径](https://arxiv.org/html/2403.11314v1)

v1 §§2–4。用规则数量等已知伪相关构造对照，并比较整证 BART 与逐步 proposals＋符号检查的路径。后者在受测置换中较稳，仍会提出不存在或不适用规则、误匹配或没搜全。对照一起改变训练监督粒度、验证器和推理长度；没有把增益单归符号器，也不把合成命题逻辑成功率当任意任务的可信链。

### [冻结模型 VQA：Caption 与投影向量的成对对照](https://arxiv.org/html/2403.11317v1)

v1 §§3–6、Table 1。冻结的 CLIP 与 Flan-T5 XL 共用经 caption 目标训练的连接器；一支先生成文字再问答，另一支直接传投影视觉向量。VQAv2 零样本 caption 更高，少样本比较随按问题、按问题加图像选择 demonstrations 变化。连接器先为 caption 训练并不对两种 consumer 中性，文字路径也多一次生成，不能写为 embedding 一般无效。Ch23 已把对齐接口、表示瓶颈、下游读出和可比成本分开。

### [FastDecode：将 Decode attention 放到 CPU KV 所在处](https://arxiv.org/pdf/2403.11421v1)

v1 PDF §§2–4、6–7.3，Figs. 9–10、13、15。在同一 Decode 内部分 S/R 阶段：GPU 处理投影和 dense 算子，每轮传当前 Q/K/V 到 R-worker，由它追加 KV 并在本地完成 attention，回传输出；与将历史 KV 分页搬回的路径相比，近端计算减少传输量级，却仍有逐层同步，序列越来越长会让两侧步时不匹配。论文以长度感知的 micro-batch 交错、按 worker 汇聚带宽调 GPU/CPU 平衡。不同于把 Prefill 与 Decode 分池。

Fig. 9 为 24 GB A10、FP16 Llama-7B/13B（短提示、生成序列总长 1024）；FastDecode 另有至多四台双路 EPYC 节点，经 InfiniBand，基线只用 GPU 节点，vLLM 有 256 GB CPU swap。B=1024 相比 B=128 的产生间隔约大 3.5 倍；Fig. 13 短序列多加 socket 反而可能不升；Fig. 15 的同步 profiling 有发送/复制/空等，不能当异步生产比例。无匹配整机成本、请求到达/队列、TTFT 或 SLO 等价，不采总成本收益；精确硬件型号/完整提示长度和开放并发未披露。Ch52 已覆盖 decode 内异构分派、近端算与迁移／重算三选及小批、链路和拥塞反侧。

### [InsCL：按指令相似度与信息代理选择 Replay](https://arxiv.org/html/2403.11435v1)

v1 §§3–4，以指令表示量任务距离，再用 InsInfo 选择回放内容；随机回放与无回放在有限 16 任务及多个顺序比较。学到的不等真实重要性，嵌入距离依赖表示，选样和旧数据持有要付费；多顺序改善不证明任意分布的持续学习或可避免存原数据。

### [增量 CLIP Adapter 与拒绝路由](https://arxiv.org/html/2403.11549v1)

v1 §§3–5、Tables 1–3、App. C/E。冻结 CLIP、维护任务路由和 LoRA experts，DDAS 自编码器重构代理判见过任务，阈值外退回原分支。ViT-B/16 的 MTIL 与 CIFAR100 比较、阈值及 router 消融支持受测应用；训练知道任务、部署要识别、固定 threshold 会随新任务失配。额外选择器、保留权重和运行费用使训练参数减少不等部署净降。Ch30 已覆盖选择器与新增 adapter 的状态、误路由及 fallback；不声称普适未知检测。

### [Counting-Stars v1：分散多证据读出](https://arxiv.org/html/2403.11802v1)

v1 §§2–3、Fig. 3/4、Table 1。星记来自合成长文插入，先以列出而非求和弱化算术混杂，再比较证据数、密度、载体与长度。GPT-4 Turbo/Kimi Chat 只在实际配置的多针设置中胜负，超长测试出现随机数和命中退步；特定位置图不能推翻通常的 lost-in-the-middle，名单提取不是综合、冲突消解或 2M 无损上下文。v3/v4 的分项和 F1 不回填。Ch22 已写位置、分散证据和真实任务约束。

### [LLMS：端侧共享模型后的 KV 上下文切换](https://arxiv.org/html/2403.11805v1)

v1 §§2–5、Tables 1–3/Fig. 13。共享一份底座不等多个 app 可互读的 KV；LLMS 区分 app/LLM 的上下文生命周期，以 chunk 为换出、压缩与复读对象，恢复阶段把 I/O 与可重算片段安排在不同资源上，并用提前换出和容忍度队列管理驻留。手机/边缘设备、合成使用 trace、LMK/全量 swap/带量化的 chunk swap 对比支持所测切换时间；压缩的质量容忍估计与未来 workload 未必同分布，重算占设备，后台 I/O 与前台竞争。论文不是操作系统完整隔离验证、生产尾 SLO 或共享隐私保证。Ch45 已把身份先于复用、压缩后恢复、I/O／重算争用和生命周期放在同一条链。

### [用 Meta-ICL 训练测试组合外推](https://arxiv.org/html/2403.11834v1)

v1 §§3–5、Table 1。以输入输出对构成 episode 并可打乱标签，因果模型从零开始学习看前缀支持例再预测；SCAN/COGS/GEO 控制支持示例数、训练 episode 长度和标签打乱，部分 baseline 引自文献、GEO 未做同样消融。组合任务是任务特定的 holdout，不是基础模型照搬训练便得通用零样本；“zero-shot”区分没见测试组合与依旧可看训练支持例。

### [Larimar：可写潜变量记忆与读出范围](https://arxiv.org/html/2403.11901v1)

v1 §§2–5、Table 2/3 和 Apps. B/D/E。文本编码器和 memory-conditioned decoder 是先训练的，新增事实写的是分布式外部记忆而非再对该事实更新底座；读出范围由另一个判定影响。CounterFact 的相对概率成功、ZsRE exact-match、邻域与同义改述不同；顺序结果依赖固定 reference memory 和已知评价实体，batch 再大改述泛化会降。作者单 A100 编辑耗时是 10 次均值，非全量训练、线上请求或内容真值/安全删除；App. B scope/no-memory 消融也不等跨场景记忆自动可信。

### [条件扩散：从平滑密度推 score 逼近与估计界](https://arxiv.org/html/2403.11968v1)

v1 §2、Assumptions 3.1/3.3、Theorems 3.2/3.4、§4。Hölder 条件密度、轻尾与有界条件下可为 score 作存在性逼近；更快率与对应估计结论还需指数尾因子的上下界等条件。通过扩散局部多项式分别近似密度与梯度，不把 score 本身的光滑性当隐含免费假设；作者的 minimax 比较在给定函数类/度量下，不是任意 CFG scale、实际 DiT/优化器或文本引导 perceptual quality 的保证。不展开本主线之外的应用。

### [EnvGen：把生成模型移动到训练环境提案](https://arxiv.org/html/2403.12014v1)

v1 §§2–4、Tables 1–3/6。LLM 候选是可执行 simulator 配置，不是世界预测生成器或直接控制器；短训练测弱项，再把目标技能回馈生成下轮配置，小策略仍用于动作。Crafter 包括加等量原环境步数的对照、目标环境最后 1M 步计分；Heist 亦有多随机种子及失败局部。新增生成配置、模拟步和筛选是成本，不能拿减少 LLM 调用量当总训练/P95 获益或实机泛化。

### [RouterBench：质量—价格前沿和 oracle 差距](https://arxiv.org/html/2403.12031v1)

v1 §§3–6、Figs. 4/6。登记模型回答、评分和价格，比较固定模型混合的 Zero Router、预测 KNN/MLP、带后验评分的级联或 oracle。预测测试使用任务内 70/30，MT-Bench 对该拆分不足；部分低成本点似有收益，但有任务落后 Zero Router，而 oracle 多知道最终成绩。历史价格、固定模型回答与评价器不代表动态输入长度、流量、尾延迟、排队或在线生产成本；全部生成后选择还需计所有生成。Ch56 已区分可部署路由特征与后验、在线资源与质量验收。

### [VFusion3D：把视频扩散的多视图监督蒸馏给静态 3D 生成](https://arxiv.org/html/2403.12034v1)

v1 §§3–4、用户对照与限制。经真实渲染资产适配的 video prior 批量生成多视角序列，再训练从单图到 3D 表示的前馈模型；昂贵前端合成数据可被摊给消费者，不是没有产生较大量视频或筛选成本。图像／渲染评价与偏好比较不证明未观测面真值、跨域材质或物理动态；采静态 3D 分支，不写入 World Model 动力学。

### [置信度读出 v2](https://arxiv.org/html/2306.13063v2)

原榜 #1048（v1→v2）。§§3、5.3–5.4/App. B 与 v1 核对：原版已比较文字自信、一致性和 hybrid，本次把同一样本预算下的 prompt、sampling、aggregation 分开并加 Pair-Rank、Avg-Conf 等条件及白盒概率参照。其 ECE 与失败 AUROC 在部分数据集最优聚合不一致。多次调用、问题分布、bin 和标签有关，不能把自报分数当保证或把重采样结果继承到新模型。

### [ICAE v3：撤下原附加适用证据](https://arxiv.org/html/2307.06945v3)

原榜 #1064（v2→v3）。两版比较下，主线 slot 编码、autoencoding、生成前的压缩再生成及分段拼接仍在；v2 Table 4 的独立文档 reranking 和 Appendix E 的压缩长度 sweep/逻辑题/专用 summarization 在 v3 不保留。不得用 v3 来支持这几项，也不推断旧研究结论被作者正式推翻；保留实际更窄的文本生成、重建和延迟路径。

### [RLCD v3：把偏好信号与风格混杂分开](https://arxiv.org/html/2307.12950v3)

原榜 #1071（v2→v3）。App. J/K/M 新查 held-out 人类偏好 reward、输出长度、多样性、对生成偏好对的自动判断与混用部分人工文本，方法主路径未变。相同模型规模下帮助验证分布内偏好差别，也显露部分任务输出更长；这不是全面去除长度偏差、真实人群评价或安全认证。

### [OmniQuant v3：补不对称位宽实验](https://arxiv.org/html/2308.13137v3)

原榜 #1089（v2→v3）。App. A 追加 asymmetric W/A bits 的 Table A17，与同版表的权重、激活和完整位宽分列；Falcon-180B、16 样本、跨 calibration 集不是 v3 首次。块内 learnable clipping/等价变换未变。W4A8/W4A6/W8A4 读出是特定权重—激活质量对照，不证明三者同硬件延迟、接口兼容或有相同 kernel；Ch49 已把表示、质量及真实硬件代价分别验收。

### [OpenChat v2：对混源监督拆分诊断](https://arxiv.org/html/2309.11235v2)

原榜 #1113（v1→v2），v2 §5.4/Fig. 6、App. D/E Figs. 7–8 与 v1 比较新增类内下采样、类条件 prompt 和两评价器一致性证据；C-RLFT 主线未重新发明。语料分布、数据量、训练预算和 GPT 类评价器可能共变；对照支持数据标签处理是单独设计面，不证明标签自身因果或任意训练预算收益。

### [BAMBOO v2：以相同长文加上下文位置和压缩对照](https://arxiv.org/html/2309.13345v2)

原榜 #1119，03-17 提交的 v2 是此榜修订；03-19 09:00:32Z 提交的 v3 不当成同榜。v2 §4.3/Tables 4–7 把只含支持证据、完整上下文、不同放置和将短窗模型加压缩与原生长窗分开，早版更简略。4k/16k 和任务方法共同限制解释；只支持把可见证据、位置、模型方案分账，不把整篇长窗当一个统一质量数。Ch22 已覆盖这些比较轴。

### [LURE v2：把对象幻觉修正放回更多评价轴](https://arxiv.org/html/2310.00754v2)

原榜 #1131（v1→v2）；v2 Appendix B.3–B.5 Tables 11–15 增补图注类指标、ImageNet/CC 人评及 POPE/MME。自动纠正后 caption 的数据、提示与 judge 协议不同；有负例/假负例分母不完整的指标须说明，不折算跨表结论。原 co-occurrence、位置与不确定性诊断不是新因果证据。

### [LLM-KICK v2：量化和 K-shot 的压缩反侧](https://arxiv.org/html/2310.01382v2)

原榜 #1136（v1→v2），v2 App. A.6 Table 2 和 A.7 Fig. 14 增加 AWQ、LLM.int8 比较和 Wanda 不同 K-shot，范围保留 Vicuna 与所列任务。数据集、judge 和压缩运行点各异，新增的是对任务与 prompting 改变时不能用原单点排序的证据；不验真实 kernel 加速或普遍能力相容。

### [Tokenizer Choice v4：语料公平和任务性能不是同一代理](https://arxiv.org/html/2310.08754v4)

原榜 #1164（v3→v4）。系列的 24 个训练 tokenizer 与两个现成基线、26 个 2.6B 模型主体已见前版；v4 的 Fig. 4 增按语言/模型设定的 Spearman 读出及可复查下游汇总、每词训练成本。分词效率和零样本成绩相关不是因果；同 token 数下真实文本量也随分词改变。Ch11 已区分词元长度、成本与质量，并未把代理当唯一选型依据。

### [CLEX v2：位置外推控制与新模型](https://arxiv.org/html/2310.16450v2)

原榜 #1187（v1→v2）；v2 App. B.1–B.4/Tables 2–8 新增频率诊断、不同模型长度表、常量动力学/尺度消融与任务分项。随归一化长度演化的 PE 主机制不重记，原 PPL 例与任务分项不是一件事。Phi-2/Mixtral 的 PPL 证据不推出 256K 可综合、运行资源或下一模型相同外推。Ch22 已要求位置外推、任务利用和内存成本分别验收。

### [LoRA 表达能力 v3：层组、非均匀 rank 和尺寸前提](https://arxiv.org/html/2310.17513v3)

原榜 #1193（v2→v3）。v2 已有 FNN/Transformer 表达性与部分非奇异条件；v3 §3.3、Appendix E/H 让组内各层预算和未对齐尺寸的限制可定位，§5/App. G 以 GLUE 的 RoBERTa 对照预训练/随机初始化及 rank。层乘积差的 rank 与各层预算之和需要非奇异/分组条件，Transformer 结论有不同的矩阵条件，不是处处可选同一阈值。存在某组更新与训练能找到、任务迁移或不退化不同；Ch30 已将 rank、结构、假设和单独验收写在同一 owner，报告保留具体限定。

### [Blackwell：GTC 的机柜级 NVLink 公告](https://www.youtube.com/watch?v=Y2F8yisiS6E)

[GTC 2024 日程](https://nvidianews.nvidia.com/news/see-the-future-at-gtc-2024-nvidias-jensen-huang-to-unveil-latest-breakthroughs-in-accelerated-computing-generative-aiand-robotics)与[当日 slide deck](https://s201.q4cdn.com/141608511/files/doc_events/2024/Mar/18/NVIDIA_GTC2024-Keynote.pdf)联合定现场宣布的北京时间日。厂商 [Blackwell 公告](https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing)区分 GPU 内两 die 接口、机柜内第五代 NVLink Switch、多节点外部网络；GB200 NVL72 组合 36 个 Grace Blackwell Superchip、72 GPU 和 36 Grace CPU。更大硬件域允许新的 TP/MoE 放置，但不会改变 collective 逻辑或保证任意通信都本地，也不应把 die-to-die、单 GPU 端口与全域双向总量混用。合作伙伴可用性是后续安排。未采用厂商性能/能耗；不同精度、硬件平台、模型及拓扑，完整并发、序列与 SLO 的等价对照不足。Ch36 已有 collective/algo/物理拓扑三层，厂商架构实例不新增书稿。

### [NVIDIA NIM：模型打包与推理服务接口区分](https://developer.nvidia.com/blog/nvidia-nim-offers-optimized-inference-microservices-for-deploying-ai-models-at-scale/)

采用技术说明 Figure 1 和[当期新闻稿](https://nvidianews.nvidia.com/news/generative-ai-microservices-for-developers)交集：模型函数外部是服务 API，后端可打包模型、优化引擎与 runtime；在托管 catalog 测试和下载容器部署分别是不同可用性事件，不能从接口相似推任意 GPU 自动可执行、版本相同、数据约束或吞吐。技术公文原始发布字段 03-18 22:00Z（03-19 BJT），当前页面后来修改的细节不回填。广泛下载 [Computex 06-02](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-NIM-Revolutionizes-Model-Deployment-Now-Available-to-Transform-Worlds-Millions-of-Developers-Into-Generative-AI-Developers/default.aspx) 是另一个事件。Ch42 已有 API、artifact/engine/profile/config 与执行身份分账。

### [TensorRT-LLM 开发分支 #1316：构建、执行器与采样默认](https://github.com/NVIDIA/TensorRT-LLM/discussions/1316)

当窗 [开发镜像提交 66ca3378](https://github.com/NVIDIA/TensorRT-LLM/commit/66ca3378c61efa3154ed34a48cfc362351405eef)及 [Executor 文档](https://github.com/NVIDIA/TensorRT-LLM/blob/66ca3378c61efa3154ed34a48cfc362351405eef/docs/source/executor.md)：构建/开箱的 GPT、Qwen 转换与 unified build 将若干能力提前变成 engine build contract；Python 绑定对 C++ 批合、enqueue、流式响应与取消不是重命名一层命令，而是调用和状态交接变化。公告还明确默认切 deterministic AIR Top-P，发布补丁有 [AIR kernel](https://github.com/NVIDIA/TensorRT-LLM/blob/66ca3378c61efa3154ed34a48cfc362351405eef/cpp/tensorrt_llm/kernels/samplingAirTopPKernels.cu)及源码测试。丢 SamplingConfig tensor 字段和 SmoothQuant LLaMA 转换是局部纠错信号；API 变更与修复标签不能替代带同请求、输出分布和 shape 的回归，本次只核公开说明/代码，不签数值等价。实际是 dev 更新，不是旧 0.8.0 补发、0.9.0 GA、Blackwell 运行或重跑 benchmark。Ch49 已要求分别验证构建参数、运行配置与默认执行路径。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [Seed 年度目录](https://seed.bytedance.com/en/public_papers)：英语分页条数低于 API 总数，后续页不能返回缺项；03-19 的完整研究/博客覆盖不能从可见子集推出。仅在出现可公开访问且有日期的早期完整官方目录、历史快照或本窗具名技术原件时，按 [本日 Seed 入口](../_sources/daily-20240320/DISCOVERY.md#每日机构来源)定点重开。目录录入不替代首公开。
- [AnimateDiff-Lightning：03-19 HF Add report](https://huggingface.co/ByteDance/AnimateDiff-Lightning/commit/4b274fa422aed5e70c0a4f1680cd34e8aa6544b9) 表明同核心报告已写入当时项目，但不能证明在 03-19 16:00Z 前对无登录访客公开。实际公开的 03-20 捕获证明得更晚；报告首公开区间跨北京日。待取得截止前的无登录公共捕获、可信发布/仓库公开日志或当窗可核的作者公共发布，才检查是 03-19 作者稿与权重事件、还是仅下一日 arXiv 公开；不重复计论文。[定点原据](../_sources/daily-20240320/DISCOVERY.md#animatediff-lightning-首公开归属)。
- 用户暂停的腾讯混元源与 [OpenReview 来源组](https://openreview.net/)中的指定排除项。未恢复、未访问等价或不可分割材料。仅在用户明确重授、且本窗对该源确有涉及或触发时核指定原件、日期和采用边界；不是缺口被证明为空，也不对被排除材料作机制结论。

窗外线索，不阻塞本窗：[Meta SceneScript](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 原作者博客日期 03-20；Kimi 200 万字产品内测的 03-19 转述指向 03-18 事件且不提供技术证据。仅路由到相应日期、不移动现有候选。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

复核全部 35 个候选的准入、证据段及 Books 处置。用历史公榜确认 21 个 New、11 个 Replacement；对 ICAE 遗留结论、概率校准与失败排序、量化/外推控制等修订核对实际变化，其他 5～6 分按标准审阅，三条工程公开事件只加深其受影响的设计和发布契约。复查应用型车辆路线、对照混杂的 JORA/StateFlow、普通修订、Kimi 转述及 AnimateDiff-Lightning 先行文件等排除或隔离样本；抽查不代表全榜召回。复核 GTC 当日宣布、NIM 技术说明与 TensorRT-LLM 开发分支，不将其合为同一可部署版本。Ch52 已写近端计算与搬运/重算的比较，Ch45 已写带身份和寿命的恢复路径；不为重复例证改书。§5 已保明确恢复条件。V3、链接及空白检查通过；没有实验复现或部署实测。
