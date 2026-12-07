# Daily Research — 2025-04-18

**规范：** V3
**窗口：** 2025-04-17 ～ 2025-04-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:23:00+08:00

## 1. 结论

已恢复该窗 arXiv CS 真实公开榜，364 New、39 Cross、283 Replacement，不是全榜审阅量。本窗有 28 项新材料（12 深入、16 标准）及一项既有家族的重要修订。机构合发正文按官网标注的公开日补一项，论文、代码与权重的公开时点不随之确定。Ch54 的 GPU 变长译码、Ch33 的扩散策略概率估计和 Ch24 的视频历史预算均已整合，独立写后通过。机构目录缺口按原件范围隔离，不将报告覆盖推为无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 实读 Research 日近档、官方 RSS、直播、三个实际正文回放和[首版 CLI 的独立处置](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md#openai首包准入三篇原文日期分别保留) | 受阻 | CLI 已独立准入；另三份正文各自 RSS 与同文可读时间边界未定，不用直播钟点代首次公开 |
| SRC-ANTHROPIC | [Research、News、Engineering 的实际历史卡](../_sources/daily-20250418/ORG_A.md#src-anthropic三种目录的实际夹窗) | 已检查 | 近邻卡 04-16 Claude Research 和 04-18 Claude Code best practices 在两侧；仅限实读切片 |
| SRC-GOOGLE-AI | [Research Blog、DeepMind 日近卡、Publications 两个真实回放](../_sources/daily-20250418/ORG_A.md#src-google-aiblogdeepmind-与-publications-分开) | 受阻 | 04-17 AI for Science 超范围；Flash 明确北京 04-18；Pubs 夹窗实卡无法逐件定日 |
| SRC-META-AI | [五项公告实档、官方下载和逐项时间界](../_sources/daily-20250418/ORG_B.md#meta-fair合发公告和子项分开)，官网标 04-17，按合同入一篇技术披露 | 受阻 | 只限论文、代码、权重的分别公开和历史逐日目录；合发正文已读。次日抓档不改官网公开日 |
| SRC-QWEN | [Qwen3、QVQ-Max 实际分页夹窗](../_sources/daily-20250418/ORG_B.md#其他每日入口的局部覆盖) | 已检查 | 限 Blog 可见切片 |
| SRC-DEEPSEEK | [API V3-0324 与 R1-0528](https://api-docs.deepseek.com/updates/#date-2025-03-24)夹窗 | 受阻 | DeepSeek-V3、DeepGEMM 具名仓共享限流，API 日志不代表全研究 |
| SRC-MOONSHOT | [Kimi 平台实际变更](https://platform.kimi.com/blog/posts/changelog) 04-07／05-06 夹窗 | 受阻 | 不拿平台覆盖代具名仓的公开历史 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，不访问、不替代 | 受阻 | 用户恢复后才可定点重开；不作零命中或覆盖证明 |
| SRC-ZAI | [旧 Research 到当前目录、GLM-4 04-14 作者 README](../_sources/daily-20250418/ORG_B.md#其他每日入口的局部覆盖) | 受阻 | 无本窗的历史卡或可核公开原件 |
| SRC-BYTEDANCE-SEED | [实际论文及博客分页，首看在窗唯一具名公告与固定模型卡](../_sources/daily-20250418/ORG_B.md#seed实际目录及-ui-tars-15) | 已检查 | UI-TARS-1.5 宣布与 HF 写入不混；新 RL 机制或等预算改进证据不足，独立排除通过 |
| SRC-BAIDU-ERNIE | [现技术导航与两篇窗外百度云原文](../_sources/daily-20250418/ORG_B.md#其他每日入口的局部覆盖) | 受阻 | 旧技术目录没有取得可定本窗日期的条目 |
| SRC-XIAOMI-MIMO | [首代模型资产与 Q1 官方披露](../_sources/daily-20250418/ORG_B.md#其他每日入口的局部覆盖) | 受阻 | 所核 Base 工件在窗后；首代官方披露是月级，未证本窗发布；重开需可定日的官方首次发布依据 |
| SRC-MINIMAX | [双语技术目录、04-02 与 04-14 具名官文](../_sources/daily-20250418/ORG_B.md#其他每日入口的局部覆盖) | 受阻 | 缺实际当日 Agent 技术目录或模型的具名原件；不报零 |
| SRC-ARXIV | [两份同日实际原榜](../_sources/daily-20250418/DISCOVERY.md#原榜)与主题补检、[具名修订](../_sources/daily-20250418/INDEPENDENT_REPLACEMENTS.md)、[三项补查](../_sources/daily-20250418/INDEPENDENT_SUPPLEMENT.md) | 已检查 | 限主题切片与具名修订，非全榜逐项 |
| SRC-OPENREVIEW | 只定点核 FLIP 的会前同稿，见[具名回执](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md#flip-347可按唯一已证的-arxiv-公告日准入) | 受阻 | 具名 API 请求返回 403，不重试；已证的 arXiv v1 公告和正式证据不受影响。仅有可信的更早可读同稿时重开家族归属 |

## 3. 候选与判断

下列含已有独立准入的本窗新材料和一项当窗修订；后者不重复计算原家族。机构来源中首公开日期未能确定的工件不入候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SFT or RL?](https://arxiv.org/html/2504.11468v1) | 2025-04-17 | 相同任务中先复制视觉推理轨迹未必优于直接按结果更新；3 + 2 + 2 = 7 | 深入完成 | 仅报告：模型、人口、训练起点和奖励组合限定的反侧 |
| [ReTool](https://arxiv.org/html/2504.11536v1) | 2025-04-17 | 训练循环执行工具后继续生成，屏蔽观察的 policy loss；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 观察条件和动作 loss](../../../../books/part-04-training-system/33-grpo.md#L2020) |
| [NodeRAG](https://arxiv.org/html/2504.11544v1) | 2025-04-17 | 节点身份、路由及作为证据返回的资格分离；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 关系导航](../../../../books/part-07-agent/76-rag.md#关系导航要分开实体身份边语义与查询约束) |
| [DFloat11](https://arxiv.org/html/2504.11651v1) | 2025-04-17 | 指数变长译码，通过块内 offset 还原原权重顺序；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 GPU 变长译码的两遍输出定位](../../../../books/part-05-inference-system/54-gpu-memory.md#lossless-weight-compression-需要与-gemm-tiling-联合调度)，独立写后通过 |
| [Climbing the Ladder](https://arxiv.org/html/2504.11741v1) | 2025-04-17 | 按基准难度切片隔离示范增加后仍停滞的人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：参照模型和 AIME24 小题集不支持通用 SFT 上限 |
| [CPU–GPU Coupled Inference](https://arxiv.org/html/2504.11750v1) | 2025-04-17 | 把 launch/queue 的手头证据用于识别 batch 改变的瓶颈；3 + 2 + 2 = 7 | 深入完成 | 仅报告：同代条件的受限硬件对照 |
| [Shared RAG-DCache](https://arxiv.org/html/2504.11765v1) | 2025-04-17 | 在等待间隙提前准备可跨实例读取的磁盘 KV；3 + 2 + 2 = 7 | 深入完成 | 仅报告：具体共盘与预取实现，不改变 KV 身份约束 |
| [InferSave](https://arxiv.org/html/2504.11816v1) | 2025-04-17 | 按阶段实测校准计算预算并结合容量门挑选 VM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：价格/负载、在线和离线分开 |
| [d1](https://arxiv.org/html/2504.12216v1) | 2025-04-17 | 为非自回归 mask 扩散训练引入近似概率的组相对更新；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#diffusion-policy-的-credit-需要覆盖整条去噪轨迹)，独立写后通过 |
| [Trajectory Following](https://arxiv.org/html/2504.12299v1) | 2025-04-17 | 依据参考的不同未来条件评估偏航后恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：游戏任务可视轨迹不是实机行动验证 |
| [REAL](https://arxiv.org/html/2504.11543v1) | 2025-04-17 | 模拟终态校验与语义回答评价分开；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L76) |
| [VLM Embedding SAE](https://arxiv.org/html/2504.11695v1) | 2025-04-17 | 分离方向相似与配对跨模态激活；3+2+2=7 | 深入完成 | 仅报告：有限模型和重复种子的诊断 |
| [Progent](https://arxiv.org/html/2504.11703v1#S5.SS2) | 2025-04-17 | 行动提案与可信执行器的规则相分；3+3+2=8 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#L70)；仅防御证据 |
| [Explicit Rollback](https://arxiv.org/html/2504.11788v1) | 2025-04-17 | 把何时失败与回到哪一步分开测；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#L42) 的非事务回退 |
| [Goal-Directedness](https://arxiv.org/html/2504.11844v1) | 2025-04-17 | 复合任务回报以子任务能力反事实校准；2+2+2=6 | 标准完成 | 仅报告：固定参照和试验人口的对照 |
| [Video Diffusion Attention](https://arxiv.org/html/2504.12027v1) | 2025-04-17 | 分别扰动空间和时间读取定位视频质量变化；3+2+2=7 | 深入完成 | 仅报告：局部探针与任务反侧 |
| [RRPO](https://arxiv.org/html/2504.12083v1) | 2025-04-17 | 片段偏好与整条 chosen 轨迹参考项分开，原式有冲突；3+2+2=7 | 深入完成 | 仅报告：保留正文和附录矛盾，不采用公式 |
| [ECD](https://arxiv.org/html/2504.12137v1) | 2025-04-17 | 视觉证据分类器在原候选支持内重评分；2+2+2=6 | 标准完成 | 仅报告：固定模型与物体测试条件 |
| [DocBlocks](https://arxiv.org/html/2504.12140v1) | 2025-04-17 | 仅当前块为监督、上文仍是条件；2+2+2=6 | 标准完成 | 仅报告：文级及按句对齐指标不互证 |
| [FLIP](https://arxiv.org/html/2504.12256v1) | 2025-04-17 | 固定推理器的离线评价受视觉表征条件影响；2+1+2=5 | 标准完成 | 仅报告：三张表不共享分母，不作通用能力或权限证明 |
| [VGDFR](https://arxiv.org/html/2504.12259v1) | 2025-04-17 | 联合选择重编码和续去噪状态的接点；3+2+2=7 | 深入完成 | 仅报告：速度与质量、计算网格分别限定 |
| [Transformer Approximation](https://arxiv.org/abs/2504.12175v1) | 2025-04-17 | 固定长度函数族的表示充分界与统计上界分开；2+2+2=6 | 标准完成 | 仅报告：不外推训练求解或跨长度 |
| [FramePack 作者 PDF](https://web.archive.org/web/20250417095920id_/https://lllyasviel.github.io/frame_pack_gitpage/pack.pdf) | 2025-04-17 | 历史条件按优先级分档，几何和上界与整数尾部有别；3+3+2=8 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#自产画面压缩历史和-teacher-参照要在训练中对齐)，独立写后通过 |
| [Codex CLI 首包](https://registry.npmjs.org/@openai%2fcodex) | 2025-04-17 | 固定版本把模型提案、审批和宿主执行分为不同组件；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#L751)；仅静态防护证据 |
| [FastCuRL v2](https://arxiv.org/html/2503.17287v2) | 2025-04-17 | 重要修订：同训练前序下约束输出长度的反例，不重复评分 | 深入完成 | 仅报告：限定训练长度／吞吐／质量口径 |
| [图文内容审核](https://arxiv.org/html/2504.11707v1#S3.T3) | 2025-04-17 | 生成后图文联合审核需分验不同工作点；2+1+2=5 | 标准完成 | 仅报告：防御工作点，不给生产阈值或新权限 |
| [Human Aligned Compression](https://arxiv.org/html/2504.12255v1#S4.T2) | 2025-04-17 | 分类前增加压缩后，应以完整防御链重做评估；2+1+2=5 | 标准完成 | 仅报告：干净数据反侧与开销，不改授权路径 |
| [Adjoint Sampling](https://arxiv.org/html/2504.11713v1#S3.SS3) | 2025-04-17 | 理想投影保持当轮终态边缘但改变条件路径；2+1+2=5 | 标准完成 | 仅报告：限通用人工分布，不推广到学科应用 |
| [Meta FAIR：Perception、Localization 与 Reasoning 合发](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/) | 2025-04-17 | 披露语言条件三维定位和以双角色多轮轨迹生成协作训练数据的接口；2+2+1=5 | 标准完成 | 仅报告：官文披露的机制范围，不采性能数字、不替子工件定日 |

## 4. 证据与知识整合

### [SFT or RL?](https://arxiv.org/html/2504.11468v1)

[必要证据](../_sources/daily-20250418/EVIDENCE.md#4-sft-or-rl)区分 25K SFT→GRPO/直接 GRPO 与 Table 5 奖励消融。样本来源并非相同实验人口，反思语言不能证明内部自我反思；有限对照不否定一般 SFT。

### [ReTool](https://arxiv.org/html/2504.11536v1)

[必要证据](../_sources/daily-20250418/EVIDENCE.md#37-retool)区分执行反馈、模型动作与冷启动，采用解释器输出只作条件的模型边界；训练 step 不能代所有工具调用和训练费用。

### [NodeRAG](https://arxiv.org/html/2504.11544v1)

[必要证据](../_sources/daily-20250418/EVIDENCE.md#40-noderag)区分导航标签、图中身份与返回证据，在统一回答设置下只以局部消融支撑配置；不将 LLM judge 当确证或将检索 token 上升为部署净费。

### [DFloat11](https://arxiv.org/html/2504.11651v1)

[必要证据](../_sources/daily-20250418/EVIDENCE.md#70-dfloat11)核变长恢复与块内预分配，比较 CPU offload 和全驻留时分别核口径。[实际写后复核](../_sources/daily-20250418/INDEPENDENT.md#dfloat11-实际-post-与后五两处修正)确认 Ch54 只补 GPU 两遍译码、线程间输出定位与额外工作量，未把免 CPU offload 当成已全驻留时也有净加速。

### [Climbing the Ladder](https://arxiv.org/html/2504.11741v1)

[必要证据](../_sources/daily-20250418/EVIDENCE.md#119-climbing-the-ladder)将 AIME24 的单次平均与多次覆盖分开。按既定参照层级仍困难的题不证明模型或 SFT 路线没有其它改进空间。

### [CPU–GPU Coupled Inference](https://arxiv.org/html/2504.11750v1)

[必要证据及反侧](../_sources/daily-20250418/EVIDENCE.md#123-cpugpu-coupled-inference)：固定软栈比较三个主机/GPU 组合；launch interval 也含队列，batch 交叉不隔离单一硬件因素。

### [Shared RAG-DCache](https://arxiv.org/html/2504.11765v1)

[必要证据及反侧](../_sources/daily-20250418/EVIDENCE.md#128-shared-rag-dcache)：双 GPU 的所测请求只验证关闭内存缓存时的 prefill 路径；共享不是任意拼接原文本。

### [InferSave](https://arxiv.org/html/2504.11816v1)

[必要证据及反侧](../_sources/daily-20250418/EVIDENCE.md#153-infersave)：用线上驻留与离线 offload 的两个 workload 验收；吞吐阈值、实时尾延迟及模型占用不是一条曲线。

### [d1](https://arxiv.org/html/2504.12216v1)

[必要证据及反侧](../_sources/daily-20250418/EVIDENCE.md#332-d1)：实际多步采样和训练时的一步位置概率分开；mean-field 与随机提示掩码改变比率含义，耐受条件限所测 LLaDA 及长度。[Ch33 实际写后](../_sources/daily-20250418/INDEPENDENT.md#d1ch33-实际-post)保代理及费用边界。

### [Trajectory Following](https://arxiv.org/html/2504.12299v1)

[必要证据及反侧](../_sources/daily-20250418/EVIDENCE.md#364-trajectory-following)：General 设置交叉比较编码器与 IDM head，均值不代逐轨成功；限定随机游戏环境的偏离及回退。

### [REAL](https://arxiv.org/html/2504.11543v1)

[证据](../_sources/daily-20250418/NEW_EVIDENCE.md#评估权限与恢复)按 11 个环境、112 题区分动作后的模拟终态和语义裁判；41.07% 为一配置的任务成功率，既非动作置信上界也不是生产执行权限。Ch66 已覆盖。

### [VLM Embedding SAE](https://arxiv.org/html/2504.11695v1)

[比差](../_sources/daily-20250418/INDEPENDENT_NEW.md#表征对齐与生成)在所测 SigLIP2 配对数据上分开词典方向相似与共激活；高激活质量不等重建贡献或因果可编辑，限诊断，另需重复训练和干预成本。

### [Progent](https://arxiv.org/html/2504.11703v1#S5.SS2)

防御指标随受测策略改变，也可能误阻正常任务。不能把人工受信策略的比较移给自动策略或开放工具，不能由分类或 schema 检查推出真实行动权限；Ch72 的独立授权边界已有覆盖。不记录复现。

### [Explicit Rollback](https://arxiv.org/html/2504.11788v1)

回到先前 URL 和裁剪路径日志不撤销外部状态。16 步内 full 与 partial 在不同对照下不都占优；多评价和导航本身有费用。Ch81 已覆盖回退和补偿边界。

### [Goal-Directedness](https://arxiv.org/html/2504.11844v1)

复合任务回报以无能力基线和反事实充分利用代理归一；明确提供子任务改变了规划问题。小分母、筛去未完成运行与额外模拟成本限制效力，不能据分数断言真实意图。

### [Video Diffusion Attention](https://arxiv.org/html/2504.12027v1)

AnimateDiff U-Net 的空间／时间注意力替换是 probe，不是删头许可；VBench 先筛 30 段已有画质问题样本，主体一致性改善伴随运动量尺反退，不能外推整个基准。

### [RRPO](https://arxiv.org/html/2504.12083v1)

正文将正 KL 置于外层负号内、附录把正 KL 加在最小化目标上，无法确认实跑分支；固定参考 Bernoulli 的 KL 梯度可正可负。所报经验对照还受学习率等配置影响，不采通用公式或稳定性结论。

### [ECD](https://arxiv.org/html/2504.12137v1)

冻结模型外的物体分类代理只在剩余支持集校正，不恢复被过滤的真实词。所测部分 A-OKVQA 切片优于普通采样但不是所有对照的赢家；附加训练和运行时间均计入。

### [DocBlocks](https://arxiv.org/html/2504.12140v1)

来源和过去目标块作为上下文，监督只落当前输出。文级一致性收益与整文译文的按句对齐评分反退共存，后者不是独立句子输入。另计逐块依赖、重排和候选调用。

### [FLIP](https://arxiv.org/html/2504.12256v1)

[独立回执](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md#flip正式离线评价证据通过)仅采固定推理器的表征敏感性；三表不作等信息或等预算的同分母比较，不推出身份、权限或通用能力，不记录操作或复现。

### [VGDFR](https://arxiv.org/html/2504.12259v1)

合并时段后重新编码、对齐噪声再去噪，最终插帧，改变的是网格和输出。单模型时间改善与 LPIPS 差异、其它量尺反退并报，不能视为相同视频、吞吐或 SLO。

### [Transformer Approximation](https://arxiv.org/abs/2504.12175v1)

近似定理限定长度、输入域和逐分量 Hölder 条件，给的是充分宽度；滑窗 ERM 界另有分布和噪声假设。二者均不保证 SGD 找到特定解或外推长度。

### [FramePack 作者 PDF](https://web.archive.org/web/20250417095920id_/https://lllyasviel.github.io/frame_pack_gitpage/pack.pdf)

本窗作者 PDF 与次日 arXiv v1 同核，回放给可见上界，不重复列家族。[实际 Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#自产画面压缩历史和-teacher-参照要在训练中对齐)只补每段几何预算与整数粒度反例。[独立写后](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md#framepackch24-实际写后-post-通过)通过。采样方向、漂移和压缩分开；小规模 A100 条件报告的是训练 batch 容量，不是吞吐或全程固定显存。

### [Codex CLI 首包](https://registry.npmjs.org/@openai%2fcodex)

[首包独立证据](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md#openai首包准入三篇原文日期分别保留)只支持固定源码下的防护职责划分，不保证所有平台和调用隔离，也不为产品文或系统卡补日期。没有运行包，Ch78 已覆盖。

### [FastCuRL v2](https://arxiv.org/html/2503.17287v2)

[旧新差分](../_sources/daily-20250418/REPLACEMENTS.md#573-fastcurl-v2同前序检查点的训练输出上限对照)支持同前序训练阶段的具体长度反例，top-p 记录变动并不是同步重跑的证明；每题多采样估单次、标准化训练步与 GPU-hour 是三种口径。

### [图文内容审核](https://arxiv.org/html/2504.11707v1#S3.T3)

外置图文双编码只改变受测分类器的工作点：对照中召回上升、精确率下降，不等误报率已核或上线阈值可直接复用。两路编码及回归另计，Ch72 已分风险检测和执行授权；不记录规避步骤。

### [Human Aligned Compression](https://arxiv.org/html/2504.12255v1#S4.T2)

完整链路的防御收益明显弱于只测裸模型时的表观收益，较广的干净分类有反退；RTX 3090 的同实验约 5→14 ms/图、不含初始化，不能代其它任务、并发或真实生产延迟。只报告防御评价及代价。

### [Adjoint Sampling](https://arxiv.org/html/2504.11713v1#S3.SS3)

精确投影与内层充分优化是理论条件；实际混用旧终态且不完全优化。人工 165 维对照里能量值分布的一维 Wasserstein-2 降低，几何距离近似不变，path-ESS 反退。不将每样本每次更新的统计换成全训练时间，不采用学科应用。

### [Meta FAIR：Perception、Localization 与 Reasoning 合发](https://ai.meta.com/blog/meta-fair-updates-perception-localization-reasoning/)

官网正文及同期存档显示 04-17，只采官方日级字段，不补时区或时分。Locate 3D 把 RGB-D 形成的点云与抬升的 2D 特征交给 3D-JEPA 编码，语言条件解码器给框与掩码；这些结果与导航、可达性、抓取是不同契约。Collaborative Reasoner 把双角色多轮异议、说服、共识放入任务，按自协作产生训练交互，Matrix 支持生成数据。官文指出协作未必改善任务；其中所给相对单模型 CoT 的最大改善没有明确同推理量，不作为等预算或泛化证据。3D 对齐、采集和理解评估分别计费，多轮采样、生成服务和训练也不由共识免费。[Ch26 感知和动作接口](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#感知与本体接口先取得证据再交给动作消费者)与 [Ch82 学习协作](../../../../books/part-07-agent/82-multi-agent.md#学习协作参数奖励与伙伴人口的变化)已分这些执行和评估责任；仅记披露，不将 PE/PLM 或 BLT 的各自工件算作该公告里的额外候选。见[来源与机制反侧](../_sources/daily-20250418/ORG_B.md#合发正文的贡献筛选)。

## 5. 缺口与下一步

- 本窗终态保留项：[FAIR 子项工件及历史目录](../_sources/daily-20250418/ORG_B.md#合发正文的贡献筛选)缺分别可定日的一手公开记录，不能以合发日推定论文、代码和权重同时公布。只在对应固定版本公开材料或原始目录恢复时定点重开，不挪已有归属、不作正面证据或 Books 依据。合发正文并非这个缺口。
- 本窗终态保留项：三篇 OpenAI 正文，以及 Google Research、DeepSeek、Moonshot、Z.ai、ERNIE、MiMo、MiniMax 的具名目录或工件日期继续按 [A/B 独立回执](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md)定点重开；MiMo 仅等本窗可定日首代正式载体，混元只有用户恢复后才访问。均不用于正面证据、Books 或无遗漏断言。
- 本窗终态保留项：FLIP 的 [OpenReview 会前同稿核对](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md#flip-347可按唯一已证的-arxiv-公告日准入)受阻。不以会期或所见月份补早稿，更不影响已证的 arXiv v1；只有取得带可信日期的更早可读同稿才重开归属，不作正面证据或 Books 依据。
- 本窗终态保留项：[#563 FourierNAT v2](https://arxiv.org/pdf/2503.07630v2#page=8) 的 Fig. 2 图例及 ROUGE 指标与图注不符，Table 1 的 27.3 BLEU 所用 refinement 次数也有版本差异。只有勘误或原始记录能按原实验运行核对曲线标签、指标以及该表行的 refinement 次数时，才定点重开该修订；当前不作正面证据，不进入 Books，不改变归档日期。

## 6. 复核

复核者：Harvey（非本日报作者，[整日独立验收](../_sources/daily-20250418/INDEPENDENT_REPLACEMENTS.md#整日独立验收)）。

回核实际来源范围、28 新加 1 修订的正文对应、三处 Books 实稿和纠错，结合[首批证据和写后](../_sources/daily-20250418/INDEPENDENT.md)、[后批](../_sources/daily-20250418/INDEPENDENT_NEW.md)、[机构及 Ch24 写后](../_sources/daily-20250418/INDEPENDENT_SOURCES_AB.md)和[三项补查](../_sources/daily-20250418/INDEPENDENT_SUPPLEMENT.md)。Meta 官文与子工件分责，外部缺口仅保留 §5 所列定点重开。

结论：通过
