# Daily Research — 2024-07-04

**规范：** V3
**窗口：** 2024-07-03 ～ 2024-07-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:15:48+08:00

## 1. 结论

当日有两类值得分开的设计选择。一类是把昂贵工作交给更便宜、更早或更专用的路径，但保留运行时的决定权：MInference 离线选注意力结构、在线选坐标；SwiftDiffusion 分开 ControlNet 与主干的执行，并把 LoRA 装载藏在有限的前几步里；S2D 则把多个目标模型共同需要的草稿能力训练进可变深度的同一草稿。另一类是测量时控制混杂：选项自身可预测不等于模型在完整问题中依赖捷径、合成的相关性标签不能直接声明真实系统分数、漏跑样本会改写评价人口。

本窗保留 31 个材料家族（29 个 arXiv 首版、1 个重要修订及 1 个机构首发工件），均对照精确版本。QSync、FormatSpread 的核心证据与 Meta 3D Gen 两组件的机构披露已早于本窗，不按 arXiv 后到重新评分。Books 仅补 Ch43 的离线结构选择和在线坐标分责；SwiftDiffusion 的具体 SDXL 结果仅留日报。历史目录、PWM 日期争议、暂停源及复核见 §5、§6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 读到末项，将 `pubDate` 转为 BJT；目标日前后的官方记录跨越 6 月 27 日至 7 月 10 日。 | 已检查 | 本次 RSS 可见日期段无窗内记录，不外推已下线作品。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和官方域对 7 月 3 日模型、Agent、可靠性窄查，回查相近公告。 | 受阻 | 现存列表未还原目标日的发布段。 |
| SRC-GOOGLE-AI | [Google Research 月归档](https://research.google/blog/2024/07/) 最早日为 7 月 9 日；[DeepMind Publications](https://deepmind.google/research/publications/page/4/) 跨 6 月 17 日到 7 月 16 日；Google Research 论文目录另作当日主题窄查。 | 受阻 | 两个可读档位未见命中；未恢复 Google Research 论文目录的目标历史日段。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与[历史混合切片](https://ai.meta.com/global_search/?page=15)当窗核对：两组件 arXiv 公告落窗，Meta 的 AssetGen / TextureGen 原始研究页均标 07-02 且已有同核心机制，见[日期处置](../_sources/daily-20240704/DISCOVERY.md)。 | 受阻 | 两个具名家族已去重，无整段高置信历史目录。 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 读至末项，44 条时间戳转 BJT，无 7 月 3 日记录。 | 已检查 | 仅 RSS 所列内容。 |
| SRC-DEEPSEEK | [更新档](https://api-docs.deepseek.com/updates/) 跨 6 月 28 日和 7 月 24/25 日；[V2 原仓](https://github.com/deepseek-ai/DeepSeek-V2) 与 [ESFT 原仓](https://github.com/deepseek-ai/ESFT) 点查。ESFT 首发正文由 arXiv 日期补齐。 | 受阻 | 产品更新档不是完整 2024 研究目录；同家族 ESFT 只计一次。 |
| SRC-MOONSHOT | [Platform Blog 日期记录](https://platform.kimi.com/blog/posts/changelog) 跨 7 月 1 日及 10 日，[MoonshotAI](https://github.com/MoonshotAI) 与 [Mooncake 时间线](https://github.com/kvcache-ai/Mooncake#-news)；当窗 arXiv v2 非新机制。 | 受阻 | 当日完整研究/技术博客段未恢复。 |
| SRC-TENCENT-HUNYUAN | 整源及不可分的同族用户暂停；未访问，也未从其他入口折返。 | 受阻 | 只有用户明确恢复才重开，不计零。 |
| SRC-ZAI | 先查[官方 Research](https://www.zhipuai.cn/zh/research)，补[发布说明](https://docs.z.ai/release-notes/new-released)和 [GLM-4 原仓](https://github.com/THUDM/GLM-4)时段窄查；[CodeGeeX WAIC 公告](https://www.zhipuai.cn/en/news/108) 指向窗外活动。 | 受阻 | 未恢复 7 月 3 日完整研究目录。 |
| SRC-BYTEDANCE-SEED | [研究论文](https://seed.bytedance.com/en/public_papers)、Blog 双语 2024 API 读到 `has_more=false`；游标、实际返回与总数见[发现记录](../_sources/daily-20240704/DISCOVERY.md#机构源的实际停点)。 | 受阻 | 可见记录无 7 月 3 日，但计数不一致；QSync 是较早会议稿，不以 arXiv 归为当天 Seed 研究。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[上架记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 原仓](https://github.com/PaddlePaddle/ERNIE) 和 7 月 3 日官方域技术窄查。 | 受阻 | API 条目不能代替历史技术稿目录，未恢复目标段。 |
| SRC-XIAOMI-MIMO | [MiMo 原仓](https://github.com/XiaomiMiMo/MiMo#-news) 首发为 2025 年 4 月，目标日尚未发布。 | 不适用 | 无。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)与 [Agent Tech](https://agent.minimax.io/docs/techblog) 的模型/多模态/系统切片；核实 7 月 3 日[官方 WAIC 原帖](https://www.minimax.cn/news/%E6%83%B3%E4%B8%8E%E6%98%9F%E9%87%8E%E6%B5%B7%E8%9E%BAai%E4%B8%BB%E5%88%9B%E5%9B%A2%E9%98%9F%E8%BF%91%E8%B7%9D%E7%A6%BB%E4%BA%A4%E6%B5%81%E6%88%91%E6%9D%A5%E5%AE%89%E6%8E%92)是展位预告，不是技术披露。 | 受阻 | 原帖已关闭；技术博客当日完整分段未恢复。 |
| SRC-ARXIV | [官方列表快照](https://web.archive.org/web/20240703125102id_/https://arxiv.org/list/cs/new) New 448／Cross 47／Replacement 302，均为全部行；对约定分类做主题筛选和负样本补检，见[发现记录](../_sources/daily-20240704/DISCOVERY.md#arxiv-日期和选择范围)。 | 已检查 | 计数为宽目录位置，不是新家族总数；未逐项关闭通用分类。 |
| SRC-OPENREVIEW | 未触发会议批次；指定单项保持暂停。 | 未触发 | 不访问指定单项或替代同族。 |
| 表外：[IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/10579088) | 定点比较 QSync 论文身份与日期，不扫描 IPDPS 整会。 | 已检查 | 无。 |
| 补检：[GitHub](https://github.com/microsoft/MInference) | MInference、ESFT、PWM、Mooncake、ColPali 等具名家族，核官方正文/仓库/实现发布异步及本窗版本差异。 | 已检查 | 当前仓库不证明逐项首次公开时刻；代码未做运行验证。 |
| 表外：[上海 AI 实验室 / InternLM](https://github.com/InternLM/InternLM#news) | 定点核两项 07-03 发布、首发卡、配置及模型代码；2.5-7B/Chat/1M 归同一版本家族，XComposer2.5 的视频输入有独立机制。 | 已检查 | 不扩扫机构。两项证据和版本账目见[发现记录](../_sources/daily-20240704/DISCOVERY.md#表外定点internlm-公开工件)。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MInference 1.0](https://arxiv.org/html/2407.02490v1) | 2024-07-03 | 离线按 head 选适合核的结构，在线为动态分支近似建索引；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#稀疏-prefill-从算法走向-engine-contract)，仅核具体缺口 |
| [SwiftDiffusion](https://arxiv.org/html/2407.02031v1) | 2024-07-03 | 跨设备拆 ControlNet 支路，以可容忍的早期去噪窗口重叠 LoRA 装载；2 + 2 + 2 = 6 | 深入完成 | 仅报告：核定外挂依赖和阶段容错是已有原则下的 SDXL 实例 |
| [InternLM-XComposer2.5-7B](https://huggingface.co/internlm/internlm-xcomposer2d5-7b/blob/853a0b4d25788700dcc208bd3a7cd7f2ab1c88f3/README.md) | 2024-07-03 | 将采样视频帧组装为带索引的长图，复用图像编码路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工件证实输入接口，不能外推无损时间信息、长输出或服务收益 |
| [S2D](https://arxiv.org/html/2407.01955v1) | 2024-07-03 | 多目标共享深度套叠草稿，单 token 置信控制早退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现成目标之间的草稿复用点，不作为通用最优策略 |
| [ESFT](https://arxiv.org/html/2407.01906v1) | 2024-07-03 | 以任务上 router 分布选择更新子集，而非改部署 routing；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21 专家化与更新边界](../../../../books/part-02-model/21-moe.md#专家化模块化与更新边界) |
| [Transformer 分布式训练实测](https://arxiv.org/html/2407.02081v1) | 2024-07-03 | 拆开通信消息大小、排队等时与 partition 带来的额外激活；2 + 2 + 2 = 6 | 标准完成 | 仅报告：BERT/PyTorch 1.10 的可诊断配置反例，不普遍排序并行策略 |
| [RankRAG](https://arxiv.org/html/2407.02485v1) | 2024-07-03 | 排序与 grounded QA 共同 instruction-tune，同一权重走两个推理阶段；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 排序与打包](../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) |
| [ReClaim](https://arxiv.org/html/2407.01796v1) | 2024-07-03 | 将引用选择提前到逐句生成之前，并对引用保留可溯源约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Claim–Evidence 生命周期](../../../../books/part-07-agent/76-rag.md#视觉证据也必须有可追踪的-claimevidence-生命周期) |
| [TokenPacker](https://arxiv.org/html/2407.02392v1) | 2024-07-03 | 低分辨率 query 分担高分辨率局部区域细节读出，不把所有 patch 交给 LLM；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 选择、合并与学习查询](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询) |
| [Choices-Only Cheater?](https://arxiv.org/html/2407.01992v1) | 2024-07-03 | 保持题干与合理干扰项，用对照分离捷径可用与捷径真实影响；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Knowledge、Use 与 Harness](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#context-evaluation-要分离-knowledgeuse-与-harness-brittleness) |
| [Reliable IR Confidence Intervals](https://arxiv.org/html/2407.02464v1) | 2024-07-03 | 少量人标校正合成相关性，另比较查询粒度的区间；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 自动 metric + 人工锚点](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自动-metric-不必冒充人工判断也可以用来减少人工样本) |
| [Generation Separability](https://arxiv.org/html/2407.01878v1) | 2024-07-03 | 对重复采样比较组间与组内生成分布，再决定 pairwise 题目是否有分辨率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 生成随机性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-校准生成随机性与训练波动分别进入误差账) |
| [Predicting vs. Acting](https://arxiv.org/html/2407.02446v1) | 2024-07-03 | 分测 base/aligned 的任意文段续写似然与长文本组织，显示偏好对齐不是无损能力叠加；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相配模型和语料下的评价分离，不把假说写成 RLHF 定律 |
| [Deciphering CoT](https://arxiv.org/html/2407.01687v1) | 2024-07-03 | 固定简单运算，改变目标频率、步数、常见旋转及显式中间输出以拆开 CoT 的混杂；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成任务反例，不签发普遍的推理忠实性解释 |
| [VSP](https://arxiv.org/html/2407.01863v1) | 2024-07-03 | 同一环境用图像/文字对照并拆感知与动作规划；2 + 1 + 2 = 5 | 标准完成 | 仅报告：地图和积木仿真中的局部诊断，不新增物理执行机制 |
| [Consistency Flow Matching](https://arxiv.org/html/2407.02398v1) | 2024-07-03 | 在同一条段内约束速度及端点一致，不依赖逐轮重蒸馏来拉直；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本次有限生成基准支持替代训练依赖，不改通用 Flow Matching 解释 |
| [Tool Documentation Compression](https://arxiv.org/html/2407.02043v1) | 2024-07-03 | 标识符保留硬 token，说明按块软压缩；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 显式工具合同](../../../../books/part-07-agent/78-tool-calling.md#tool-contract) |
| [Cross-Lingual CPT at Scale](https://arxiv.org/html/2407.02118v1) | 2024-07-03 | checkpoint 可迁移量拟为参数—数据交互，目标预算分配不能照用从头训练曲线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限语言、训练尺度及已有 checkpoint 的增量预算，不新增普遍配方 |
| [PromptIntern](https://arxiv.org/html/2407.02211v1) | 2024-07-03 | 逐步从训练样本撤稳定模板/示例以把部分 prompt 工作移到权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定型任务的前缀内部化，不等同动态用户信息压缩或 prefix cache 加速 |
| [LLaVA Image-Induced Fidelity Loss](https://arxiv.org/html/2407.02333v1) | 2024-07-03 | 同任务配对加图、替换语言 backbone 与 head 干预，定位输出语言漂移；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 读出非原证据](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#层与-head-选择改变的是读出而非原证据) |
| [Detect, Critique, Refine](https://arxiv.org/html/2407.02397v1) | 2024-07-03 | 检出必要性、生成可执行反馈、编辑三分，固定路径可换 critique 对比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限摘要任务的反馈质量证据，不将同一模型自审当外部真值 |
| [Understanding Alignment in MLLMs](https://arxiv.org/html/2407.02477v1) | 2024-07-03 | 固定底模分解 prompt/chosen/rejected，另比较离线、在线与顺序组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LLaVA 的数据构造和优化器对照，不宣布独立普遍因果 |
| [Attention Distribution and Waiver](https://arxiv.org/html/2407.01601v1) | 2024-07-03 | 直接干预 positional/feature 条件，区分大权重落点与信息写入；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 Sink 与 Outlier 诊断](../../../../books/part-02-model/14-self-attention.md#sink-与-outlier-需要跨-token跨深度共同诊断) |
| [LayTextLLM](https://arxiv.org/html/2407.01976v1) | 2024-07-03 | 每个 OCR 框产生一个与文字交错的位置向量，改变布局—词串接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖 OCR 与文档结构的输入取舍，不是任意像素 token 都可替换 |
| [Meerkat](https://arxiv.org/html/2407.01851v1) | 2024-07-03 | 音视 patch 的弱分布对齐不代替具有空间/时间支撑的强定位监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体训练接口的对照，不将局部注意图当时空真值 |
| [Theseus](https://arxiv.org/html/2407.02079v1) | 2024-07-03 | 晶圆规模上先用代理筛配置，再以较贵的细粒度模拟验选点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：晶圆设计探索模拟，不把等面积推算作为服务器选型依据 |
| [Hardmax Transformers 的聚类](https://arxiv.org/html/2407.01602v1) | 2024-07-03 | 在受限纯 attention 动力系统中从初始几何证明深度聚类与 leader；2 + 1 + 2 = 5 | 标准完成 | 仅报告：hardmax 极限的定义域不同于有限深度的 softmax LLM |
| [Equivariant Diffusion Policy](https://arxiv.org/html/2407.01812v1) | 2024-07-03 | 将旋转等变从视觉 encoder 延伸到条件去噪及绝对/相对动作表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：SO(2) 几何先验的受限行为克隆，不推出完整 SE(3) 控制保证 |
| [AdaCQR](https://arxiv.org/html/2407.01965v1) | 2024-07-03 | 向改写器同时提供稀疏词项与稠密语义的检索监督，不只验对参考问句的相似；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定检索器家族与会话搜索分布的直接约束 |
| [Model-Based Diffusion for Trajectory Optimization](https://arxiv.org/html/2407.01573v1) | 2024-07-03 | 已知动力学与目标直接给采样式 score，示范可选而非先决依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限仿真优化比较，不外推未知动力学或在线控制 |
| [ReXTime v2](https://arxiv.org/html/2406.19392v2) | 2024-07-03 | 重要修订：修复评价代码漏评 149 个样本；原 [v1](https://arxiv.org/html/2406.19392v1)，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Harness 与 Environment](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) |

## 4. 证据与知识整合

### [MInference 1.0](https://arxiv.org/html/2407.02490v1)

v1 §2–3、Algorithm 1、Appendix C.4：离线在相近 kernel FLOP 预算下，为每个 head 选择 A-shape、Vertical-Slash 或 Block-Sparse；A-shape 使用首部与局部窗，后两种依真实 prompt 估计坐标。图 2(c) 显示跨样本复用同一组坐标会下降，不能把稳定的结构误作稳定的支持集。§4/Tables 2–3 用多个长上下文模型，§4.1/C.2 的速度为单 A100 BF16，Fig. 10 分开索引生成与 kernel；质量不是逐 token 等价，短输入/任务长尾应保 dense 路径。不据本稿声明 decode 或 KV 存储下降。只围绕已有索引/TTFT 论点未覆盖的结构菜单做定点加深，并写入 [Ch43](../../../../books/part-05-inference-system/43-prefill.md#稀疏-prefill-从算法走向-engine-contract)。非写作者复核后澄清，A-shape 在给定长度下是规则支持，实际在线估坐标的是动态分支。作者[时序](https://github.com/microsoft/MInference/blob/main/README.md#more-news)注明 7 月 3 日常用 PDF 入口问题，但给出同日官方 export 正文链接。

### [SwiftDiffusion](https://arxiv.org/html/2407.02031v1)

v1 §3–4：不同 ControlNet 的去噪步依赖可并行，远端结果仍须在相应步汇合；LoRA 装载与原模型前几步异步重叠，允许初段先用无 LoRA 路径，不是精确算子等价。§6.1–2/Figs. 11–12 为 H800、SDXL、按生产 trace 分组的外挂负载、PartiPrompts；每 GPU 分钟的产图量计多卡，外挂为空时另一方案的 latency 有反侧。质量用 CLIP、相对 Diffusers 的 FID/LPIPS/SSIM 与受限人评；不证明任意风格、早期控制或 tail-SLO。只针对「启动与使用是否同一边界」和「无适配器前段能否视为等价」两处设计问题加深；[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#迭代生成与流式会话需要显式-progress-state)已有 ControlNet 延迟输入与同请求消费者，Ch24 已有按去噪相位验条件删除风险。没有再为本配置造 Books 缺口。

### [InternLM-XComposer2.5-7B](https://huggingface.co/internlm/internlm-xcomposer2d5-7b/blob/853a0b4d25788700dcc208bd3a7cd7f2ab1c88f3/README.md)

作者 07-03 News 与精确 `853a0b4…` 代码：默认先取至多 32 个视频帧，加帧序号排成复合长图，再经变换复用原图像编码器，和只处理高分辨率静态图的 4KHD 输入不同。它以压缩或舍弃时间细节换一致的图像入口；片段短暂事件、帧索引和图像巨长时的处理成本仍需验。配置的 24,576 与 wrapper 的 16,384 不是长上下文宣传数字的系统实证。首发工件缺同质量、同费用的受控对照；[次日 arXiv 正文](https://arxiv.org/html/2407.03320v1)的不同时点结果不回填。只报告此精确工件的输入机制，不改书。

### [S2D](https://arxiv.org/html/2407.01955v1)

v1 §2–3/Fig. 1：共享层前缀建立多深度草稿，置信足够先出；Verifier 仍按所选目标验证。§4/Table 2/Figs. 2–3 使用 Vicuna 7B/13B 和 Llama2 Chat 70B 等及 Spec-Bench 对照专用或共享草稿，接受长和墙钟都受目标与置信阈值约束；Appendix A 记录 V100 及 70B 另有硬件配置。不同目标的平均结果不代表同一 SLO、并发或可互换 tokenizer，草稿离线训练也计成本。

### [ESFT](https://arxiv.org/html/2407.01906v1)

v1 §2.2–3/Figs. 2–3 聚合任务的 gate 权重或 token 激活，按层选择非共享专家再冻结其他参数；路由集中性只定位可能的更新对象，非专家必要性证明。§4/Tables 1–4/Fig. 5 同基 DeepSeek-V2-Lite 与 FFT/LoRA，对齐训练 batch 32、4096 序列长度、上限 500 步及按方法的学习率；随机替代损害目标任务是选择对照，粗粒度是模拟组合，不能外推原生粗专家模型。两节点各 8 张 A100 PCIe 的作者时间与保存成本不是任意任务性能。Ch21 已分开运行路由、任务能力与参数更新边界；允许把本稿作为实例，不需要新章。

### [Transformer 分布式训练实测](https://arxiv.org/html/2407.02081v1)

v1 §3–5/Figs. 4–10 以实测 P2P/AllReduce 带宽曲线代替固定带宽，用 profiler 分开同步等待和有效通信；在 BERT/ResNet 的配置矩阵中，DP 通信包与 PP activation 分块并非同一种消息。§5 的记忆量还取决于分段与同时保留的 microbatch；流水划分不当会增加聚合显存。四个 8×A100 80GB 节点、NVLink 和 200Gbps IB 的结果支持先测消息区间和 stage peak，不能证明 PP 在同质量或任何环境全面优于 DP，更不是 Decoder-only 生产测试。

### [RankRAG](https://arxiv.org/html/2407.02485v1)

v1 §4.2–4.3 和 Table 3 将 relevance 数据混入 QA，而非只把更大检索 top-k 交生成器；推理逐候选打分，再压到较小 k，并非单次前向。§5.1–5.3 固定 Llama3-8B 骨干的 w/o reranking 分支、Fig. 5 的效率曲线及 Appendix E.2 直接揭示召回、排序成本和可用证据的取舍。九个知识问答数据和不同 retriever 不等域外证据完整性，也不拿暂停的领域应用计覆盖。Ch76 已把排序和实际 packing 划开；共同权重不改变证据交付责任。

### [ReClaim](https://arxiv.org/html/2407.01796v1)

v1 §3.2–3.5 先生成从已取回 passages 受约束复制的引用，再生成要由它支撑的句子；两阶段可交替，也比较统一生成。§4–5/Tables 2–4 比较 ALCE 及生成长度、引用一致和被归因句比例，并有 citation-only / claim-only 消融；string match 只证出处存在，不能替代蕴含或回答正确。检索失败不会被正确格式修复，也不证明额外生成路径更便宜。Ch76 已要求检索证据与逐 claim 支持各有可复查身份。

### [TokenPacker](https://arxiv.org/html/2407.02392v1)

v1 §3/Fig. 2 低分辨率视觉位置充当 query，分区吸收高分辨率和多层 K/V，再出较少视觉 token；不是先删掉高分辨率证据。§4.3–4.4/Tables 1–3、5 在 LLaVA 类任务比较 MLP、Resampler 和各组件，强压缩/细节任务并非同一质量；单 A100 的 TPS 不等同时覆盖图像编码、TTFT 及并发。Ch23 已分开选择、合并与 learned query 对细节的责任。

### [Choices-Only Cheater?](https://arxiv.org/html/2407.01992v1)

v1 §2–4/Figs. 1–3 在六个 UnifiedQA 常识数据集构造 820 个对照题，交换候选来自可兼容题，另由三名标注员检查可答性和干扰项；同模型与题族比较 question+choices、question-only 和 choices-only，观察 12 个 LLM、3/5/10-shot。对照破坏选项特征后，choices-only 能力不能解释完整题中榜单顺序；性能不变也不排除剩余捷径、个别数据集影响或题族泛化。Ch66 已分开「信息中存在信号」和「在正常 harness 下使用该信号」，不把删除输入的一次成绩写成完整使用证据。

### [Reliable IR Confidence Intervals](https://arxiv.org/html/2407.02464v1)

v1 §4 用标注子样本的「人工减自动」残差校正大样本估计；§6 的双向校准利用有序相关性标签和排名位置，给出偏乐观/偏悲观界，从总表拓展到查询层。§7–8 的 TREC-DL 和 Robust04、BM25 候选和 DCG@10 比较人标、合成、bootstrap；Fig. 2 记录 500 次实验，不同质量和人标数量下区间宽度不同。校准单位、抽样和人口须匹配，不能把合成 relevance 当人评或用总体 CI 替代单 query 置信。Ch66 对有偏自动分数和人标残差修正已有直接解释。

### [Generation Separability](https://arxiv.org/html/2407.01878v1)

v1 §3 用各模型重复生成估计高组内相似、低组间相似的分离度；§4/Figs. 5–8 在 SAMSum 等下调温度、样本数与相似函数，并对照人工和自动的偏好一致性。§5 将其带进 Elo 仍改变原有的题目人口，缺真实全局顺序，分离大也不证明哪边更好。Ch66 已把生成随机性与 scorer 校准分列，本稿保留一个可计算实例。

### [Predicting vs. Acting](https://arxiv.org/html/2407.02446v1)

v1 §2/Fig. 2 比较同家族 base 与 aligned 在文段的 PPL，并试用少量再适配；§4 的 repeated sample anchor spans 与隐表示 probe 给出「概率集中到局部长程骨架」的可测假说。语料、实例和 checkpoint 内的分布差异不等已隔离每个 SFT/RLHF 阶段；一致复现段落不是内部先规划的证明。此处 world modeling 仅指任意文段 next-token 预测，不与物理 Ch25 定义混合。

### [Deciphering CoT](https://arxiv.org/html/2407.01687v1)

v1 §3–4/Figs. 3–4、Tables 1–2 用移位 toy task 的目标序列概率、运算步数和常见位移改变难度；设隐藏/部分隐藏中间输出条件，检验可再次被模型读取的中间 token，而非只统计输出长度。对照下常见位移即使中间步骤错误也容易答对；不能把模型概率 proxy、已见训练数据猜测和确切记忆混同。结果限任务、prompt、GPT-4 版本，不能推及所有数学题或推理过程忠实性。

### [VSP](https://arxiv.org/html/2407.01863v1)

v1 §3–4/Tables 2–4、Fig. 5 用受控迷宫和 Blocks World 分解感知、规划子任务，并在同类环境换文字输入观察差距。在文字条件改善仍可有规划失败；文字还改变了表示难度，不是只开关视觉 encoder 的严格机制消融。结果支持先分开评价入口和 planner，不证明真实移动、碰撞控制或任意 VLM 的局限。

### [Consistency Flow Matching](https://arxiv.org/html/2407.02398v1)

v1 §3.2–3.3/Eqs. 4–10 把预测速度及相同终点一致性放进训练损失；分段时只强制段内较直，从而保留跨段非线性。§4/Tables 1–3、Fig. 4 对照 Rectified Flow、Consistency Model，比较 CIFAR-10 和脸/动物 256²、NFE、FID 与训练收敛；不同 baseline 的训练细节不可折成一条无条件的倍速、更少 NFE 也不等相同墙钟或生产质量。仅保留图像生成中无需额外反复蒸馏的可行机制。

### [Tool Documentation Compression](https://arxiv.org/html/2407.02043v1)

v1 §3.2–3.4 将名称/参数字段设为不可软压缩的硬 token，说明按固定长度块独立编码；§4.3–4.6/Tables 2–3 比整体软压缩，API-Bank 与 APIBench 有不同文档长度和名称错误分布。较高压缩率不等成本按同比缩减，仍要计 encoder 计算、模型适配与真正调用正确性；两 benchmark 不验证权限或副作用。Ch78 的显式工具 contract 已给出关键标识符与仅上下文说明的分责。

### [Cross-Lingual CPT at Scale](https://arxiv.org/html/2407.02118v1)

v1 §2–5/Eqs. 4–5/Table 1–2 以同样的 40 个规模并行训练英文基、中文从头和英文→中文续训；通过参数与数据项交互拟合可迁移的有效数据，而非把从头 scaling 原样套入。§5/Figs. 4–5 的最优前沿是拟合推算；英文 replay 的遗忘结果有单规模条件，语种相近/词表覆盖与训练长短仍影响收益。这里的节省按已有源 checkpoint 的增量账，不假定从零生产英文 checkpoint 不计成本。

### [PromptIntern](https://arxiv.org/html/2407.02211v1)

v1 §4 用递进日程缩稳定模板、撤示例，线上仍须给查询；§5/Tables 1–4 比压缩/直接微调，MBPP 用 pass@1、NL2F 是 exact match、NL2Bash 是 BLEU，各不互换。外部 GPT 上的 prompt 压缩与微调的开源模型不是严格相同底模；A100 上的作者计算不代表全部训练、迁移到新模板和部署缓存优势。只保留「稳定且可重训的前缀」分支，动态工具版本或租户状态不能靠调权固化。

### [LLaVA Image-Induced Fidelity Loss](https://arxiv.org/html/2407.02333v1)

v1 §3–5/Fig. 1、Table 3–4 用同问题 ±图像、14 个受控设计组合与轻量人工校准的语言识别，配对比较 Vicuna 与 Yi/Leo 等；换双语底模是所测选择中较强的修正，§5 内部 attention 干预只支持可影响读出，不证明唯一成因。正确语言并非正确内容，视觉条件与语言识别器在新语言要重校。Ch23 已把表示、访问通路与实际读出分成不同证据。

### [Detect, Critique, Refine](https://arxiv.org/html/2407.02397v1)

v1 §3–5/Tables 3–4，MiniCheck 先决定是否改，critique 写局部错误，editor 再读取原文与反馈；固定检测/修订策略更换 critique，与统一自改、通用反馈等比较。测试为 MediaSum/TofuEval 等文档支撑文本，指标有模型打分、事实正确与保持性，不能把增益归给任一检测器，也不等人工验证真实性。机制只支持在原证据可访问时分开验是否改、改哪里、是否实际修好。

### [Understanding Alignment in MLLMs](https://arxiv.org/html/2407.02477v1)

v1 §3–5/Fig. 2、Tables 2–4 使用主要同一 LLaVA 1.6-7B 配置，分解偏好数据的 prompt、chosen/rejected，BDHS 通过改变图像可见性及生成起点构造负例，也比较不同 offline/online 组合。受控数据交换支持「建对质量会掩盖优化器比较」，各 published recipe、采样成本与部分 judge 仍不等严格全预算匹配；不推出在线必优或无人工真值。模型只在所审视觉问答/幻觉基准有效性范围内评价。

### [Attention Distribution and Waiver](https://arxiv.org/html/2407.01601v1)

v1 §3.1–3.3 提出 waiver：softmax 中某些位置收走概率质量，是否有实际影响仍要看 V 的信息；§4 在特定位置编码和内部特征下改变位置/输入，看到 sink 可按不同线索出现。局部干预与热图不等跨 model 的通用成因，也不证明可无损移除大权重 token。Ch14 的 sink/outlier 分层诊断已要求从权重追踪经过 residual 的实际写入。

### [LayTextLLM](https://arxiv.org/html/2407.01976v1)

v1 §3–4 将框坐标投成一个向量并插入对应 OCR span 前，与多坐标 token、无布局文本或视觉基线分开验；训练同时含布局感知预训练及任务调优。KIE、DocVQA 提升属于这些 OCR 和文档人口；不能把训练数据差异全归给布局 token，也不把字符顺序或含图信息误认成由框坐标完整保留。

### [Meerkat](https://arxiv.org/html/2407.01851v1)

v1 §3.1–3.4/Eqs. 2–4 用 OT 匹配音视局部特征分布，再以有标注区域约束交叉注意力，最后用文本化 box 与时间区间作为输出接口。§5.3/Table 7 分别关闭弱/强对齐，在 VGG-SS、LLP 等与生成子任务观察差异；生成数据、监督强弱和输入模态同改时不宜从总体名次判断任一模块效率。语言表达合法不证明空间定位正确，也不推到同步长视频。

### [Theseus](https://arxiv.org/html/2407.02079v1)

v1 Figs. 2、6–8 与 Tables I–II 将封装、布线/功耗与可实现性先入约束，采用编译器导出工作负载结构，由轻量 GNN 与 cycle-accurate 模型形成两档搜索。Figs. 10–11 的晶粒尺度、片上/堆叠存储敏感性使优选点变化；功耗/性能是作者设计假设的仿真与对照估算，不能当实际晶圆和跨机柜 A/B，亦不证明生产良率或端到端工作负载的收益。

### [Hardmax Transformers 的聚类](https://arxiv.org/html/2407.01602v1)

v1 §1/Theorem 1.1、§2 与 Fig. 2 针对式 1.1 的纯 attention hardmax、共享几何参数及归一假设，从随深度收缩的凸包与吸引区域得到有限 cluster points，leader 在有限层到特定顶点。§6 的情感分类是机制小例，不反向证明定理覆盖真实 LLM；有限层、softmax、MLP、不同层的参数或因果 mask 不自动继承收敛结论。

### [Equivariant Diffusion Policy](https://arxiv.org/html/2407.01812v1)

v1 §4.1–4.3 把共同平面旋转施加到观察与噪声动作，并区分世界坐标的绝对位姿和局部相对位姿的变换；成立条件为去噪器满足相应的等变映射，不能只靠数据增强推导保证。§5/Tables 1–2 比 MimicGen 的 100/200/1000 条示范与非等变 Diffusion Policy 等；主表选训练内最高的评估成功率，不能当未挑选 checkpoint、任意姿态或部署安全。

### [AdaCQR](https://arxiv.org/html/2407.01965v1)

v1 §3.3–3.5 用词项与向量相关性融合为候选改写的偏好，先监督初始化再做候选对齐；§4/Tables 1–4 对 QReCC、TopiOCQA、稀疏/稠密检索及组件消融，检验改写能否实际取回目标而非只像人类改写。作用域仍是所用检索指标、索引和给定正例，不能把更高召回当答案真实性，也不保证换检索器免重校准。

### [Model-Based Diffusion for Trajectory Optimization](https://arxiv.org/html/2407.01573v1)

v1 §3–4/Fig. 2 用已知动力学和代价评估样本，逐步形成反向过程用的 score 估计，不先训练一个独立去噪器；示范只在 §4.3 做混合先验。§5/Tables 2–3 比较接触仿真里的目标回报与耗时，受动力学、样本数与温度设定；局部墙钟条件不达实时控制协议，不能授予稳定性或实际碰撞安全。

### [ReXTime v2](https://arxiv.org/html/2406.19392v2)

v2 Appendix A.1 原文指 v1 有 149 个样本未参加评价，修正后计入；这属于有效样本人口变更，不应把表格差异解释成模型下降或升级。核 v1/v2 正文与对应表结构，不用后版或另一个模型分数代算缺样本贡献；单连续时间区间的限制仍在 Appendix B.1。Ch66 已要求固定 harness、解析和评价人口，版本切换时对齐结果而非静默覆盖。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。
- 本窗外部保留：Anthropic、Google Research 论文、Meta/FAIR、DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 的目标日缺可核对的带日期研究目录；Seed 的公开 API 的总数与终止游标实际记录不一致。接收各源同日可复查快照或官方带日期对应正文后，只重开对应来源/家族。已检查范围外不支持无遗漏、零命中或 Books 证据。
- 日期外部保留：[PWM arXiv v1](https://arxiv.org/html/2407.02466v1) 确在当日公告；[原项目](https://policy-world-model.github.io/) 及作者视频/项目仓有更早时间线信号，缺可验证的早期公开状态及当时实际提供的论文版本。作者发布原始时间线、内容匹配的公开部署或存档可重开。未确定归属前不计候选、不用其支持 Books 或否定覆盖缺口。
- 保持用户暂停：腾讯混元整源及不可分同族、精确 OpenReview 项 `FDruZlKWUb`、AI for Science。暂停范围不恢复，不影响其他来源的有限证据，不为安全相关排除补采操作内容。
- 窗外独立线索：QSync 同核心 IEEE 论文的登记出版日期为 2024-05-27；与会议范围核对后先回到该历史公开事件，不在本窗重计，也不擅开 5 月补跑。

## 6. 复核

复核者：主智能体（日报原稿非作者；XComposer 补入依据由 jul04 核读精确工件后交接）

结论：通过

核对 31 项候选、证据段与日期：29 个 New、1 个 Replacement 回指原榜，1 个 XComposer 厂商工件回指发布历史与可检查实现。重点重核 MInference 动态分支、SwiftDiffusion 非等价早期适配、Choices-Only 的干扰项控制、ReXTime 漏评样本及分布式训练实测的负载限制；不把定点阅读当标准项全文复读。对早稿/纠错信号逐项处理；分层抽核 QSync、FormatSpread、Meta 3D 组件及领域/排行榜类排除。补入具名 XComposer 工件，未把 InternLM2.5-1M 的配置当机制，也未把后续论文结果回填。Ch43 由非写作者对照 §3.2 和相邻正文，澄清固定 A-shape 与动态分支而完成写后复核；SwiftDiffusion 不重复写 Ch24/Ch56。V3、章节链接和变更范围检查通过；§5 的历史保留项不是覆盖无遗漏声明。
