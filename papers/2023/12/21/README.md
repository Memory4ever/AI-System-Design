# Daily Research — 2023-12-21

**规范：** V3
**窗口：** 2023-12-20 ～ 2023-12-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T00:06:36+08:00

## 1. 结论

本窗审阅 22 个材料家族：15 项 arXiv v1（FLAP 只计新增评估）、团队发布 VideoPoet、4 项工程发布及 2 项重要修订。Ch66、Ch54 已整合并通过独立实际写后；其余不重复写书。来源限制及独立验收见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 解析 1,450 项，未见 BJT 12-20 条目；Research 夹界两份 200 真回放 | 受阻 | 两个快照均不在本窗，不能替当日索引；须具名历史原件 |
| SRC-ANTHROPIC | 12-20 Research / Index 两实际回放；[同期 Messages beta 公告与 SDK 0.8.0](../_sources/daily-20231221/SCREENING.md#机构定点续证及-messages-beta)已独立核验 | 受阻 | 已闭合具名 SDK 交付；旧 Research / Index 不提供完整可枚举的当日研究目录 |
| SRC-GOOGLE-AI | [VideoPoet 同期技术原文](https://web.archive.org/web/20231219235708id_/https://blog.research.google/2023/12/videopoet-large-language-model-for-zero.html)有时区；[DeepMind DMD 条目](https://deepmind.google/research/publications/63604/)只有目录标日；旧 Pubs 仅窗后捕获 | 受阻 | VideoPoet 已完成独核，两个机构入口不互代；无本窗 Pubs 可枚举目录 |
| SRC-META-AI | 官方域返回[整数格基约简](https://ai.meta.com/people/786716476205590/kristin-e-lauter/)范围外；旧 Research/Blog exact CDX 200 空 | 受阻 | 不能从指定路径空推历史活动为零 |
| SRC-QWEN | 现官博、72B-Chat 工件主支 12 条与 Qwen 主仓同窗无项；Qwen-VL 官方主支四个确版仅改中英文 README | 受阻 | 不把表格/外部 OCR 说明当新版模型，制品切片不替旧官博目录 |
| SRC-DEEPSEEK | 现官方研究，67B-Chat、Coder 33B Instruct 的公开工件主支 7/27 条均未见窗内变更 | 受阻 | 限这两个工件；缺历史 Research 目录 |
| SRC-MOONSHOT | 现 Blog/项目、旧公司根 exact CDX 200 空；具名 Cookbook、站点和组织配置三仓默认分支本窗实查 200 空 | 受阻 | 仅这三仓切片；需同期可读技术目录或具名正文 |
| SRC-TENCENT-HUNYUAN | 按本批指令维持暂停，不访问 | 受阻 | 未检查，不用于无发布判断 |
| SRC-ZAI | 现行 Research；CogVLM Chat 工件主支及 ChatGLM3 代码主支本窗无项；官方 CogVLM 代码主支 [#221](https://github.com/zai-org/CogVLM/pull/221) 确版 CLI 兼容进入报告 | 受阻 | 工件与代码分记，均不能替历史智谱 Research 目录 |
| SRC-BYTEDANCE-SEED | [官方分年论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)本次 200，报 12 条却未带实体 | 受阻 | 需历史实际题名/日期、CN/US 博客，不以缺字段当无活动 |
| SRC-BAIDU-ERNIE | [千帆 12 月逐日表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)当窗记录 system/function 输入计费；另两行是同一个模型的 API/SDK 调优文档 | 受阻 | 已独立准入计费边界；旧细则跳到新总页，旧博客 exact CDX 无捕获，均不证历史 Research 零活动 |
| SRC-XIAOMI-MIMO | [官方开源里程碑](https://tech.mi.com/opensource)标首个 MiMo 推理模型 2025-04 | 不适用 | 此入口在窗内尚不存在 |
| SRC-MINIMAX | 现官方博客；旧根 exact CDX 200 空、两组 Blog 查询 503 | 受阻 | 仅这些入口，不替同期具名目录或原件 |
| SRC-ARXIV | [直接历史榜、日程、四路 DataCite、首批与补批](../_sources/daily-20231221/SCREENING.md)，715 榜位分 New/Cross/Replace；四路 DataCite 到页尾、131 行去重 112；按 12 类主题补查，处理两条重要修订 | 已检查 | 只证有界主题筛选；不逐篇深审宽榜，ICPC 的更早精确公开边界未确认 |
| SRC-TENSORRT-LLM | [v0.7.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0) 确认当窗发行，定点对读 v0.6.1 GPT preview 与 v0.7.0 LLaMA 构建及请求差额 | 已检查 | 只证这组示例和实现，不将同期 tag 等同所有插件或后续小版本 |
| 表外：[Apple Machine Learning Research](https://machinelearning.apple.com/research/) | arXiv 榜、v1 和 DataCite 确认 LLM in a flash 身份 | 已检查 | 当前 Apple 目录后录与首次 arXiv 公告分开；第三方报道误将提交日作公开日不采用 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Avoiding Data Contamination in Language Model Evaluation v1](https://arxiv.org/html/2312.12343v1) | 2023-12-20 | 时标化题目构造与污染探针；2 + 1 + 2 = 5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 污染校正](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测) |
| [LLM in a flash v1](https://arxiv.org/html/2312.11514v1) | 2023-12-20 | 用激活稀疏与实际读取粒度协同约束闪存权重迁移；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 读取粒度与热门项重复搬运](../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级) |
| [vTrain v1](https://arxiv.org/html/2312.12391v1) | 2023-12-20 | 算子和通信依赖图复用于并行计划搜索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理) |
| [An Adaptive Placement and Parallelism Framework for Accelerating RLHF Training v1](https://arxiv.org/html/2312.11819v1) | 2023-12-20 | 把 RLHF 角色摆放与分阶段并行预算联合搜索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Rollout 与 Update Pool](../../../../books/part-04-training-system/36-distributed-training.md#rollout-与-update-pool-的边界可以移动但-policy-identity-不能漂移) |
| [SIFT v1](https://arxiv.org/html/2312.11875v1) | 2023-12-20 | 用梯度选固定可写坐标，优化器只消费所选部分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预训练模型中的坐标选择与有限内存对照，不外推所有初始化 |
| [ConsistentEE v1](https://arxiv.org/html/2312.11882v1) | 2023-12-20 | 训练显式停止策略、按样本难度重配正确性和深度开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限分类与生成协议，不授任意 KV 深度跳过 |
| [ADε v1](https://arxiv.org/html/2312.12275v1) | 2023-12-20 | 从固定示范策略造含探索到利用顺序的训练历史；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部网格任务的合成数据协议 |
| [MoCLE v1](https://arxiv.org/html/2312.12379v1) | 2023-12-20 | 视觉语言指令簇监督专属适配器并保留通用路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名视觉语言套件下共享路径的对照 |
| [VideoPoet 团队技术发布](https://web.archive.org/web/20231219235708id_/https://blog.research.google/2023/12/videopoet-large-language-model-for-zero.html) | 2023-12-20 | 以统一任务序列复用自回归主干，保留各模态 codec 与视频分辨率的独立成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合案例与任务配方的受限对照，不改变 Ch24 的多模态成本与提交边界 |
| [千帆 prompt_token 用量边界](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) | 2023-12-20 | 计费输入显式包括 system 与 function；1 + 2 + 1 = 4 | 深入完成 | 仅报告：具名 API 的计费版本事实 |
| [TensorRT-LLM v0.7.0：LLaMA LoRA](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0) | 2023-12-20 | 构建时可固化部分 adapter 权重，运行 UID 只控制插件权重；2 + 2 + 1 = 5 | 深入完成 | 仅报告：Ch49 已区分 engine 资产身份与运行时请求态 |
| [Anthropic Python SDK 0.8.0](https://pypi.org/pypi/anthropic/0.8.0/json) | 2023-12-20 | 旧 completion 与结构化 Messages beta 请求并存；2 + 1 + 2 = 5 | 深入完成 | 仅报告：历史 beta 协议和制品时钟，不是工具运行接口 |
| [Correlation Grouping v1](https://arxiv.org/html/2312.11488v1) | 2023-12-20 | 按相关键把会共同触发的请求及数据对象归同一 shard，减少跨节点状态消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定 Cascade 的状态放置与排队对照 |
| [Heterogeneous Chiplet Transformer v1](https://arxiv.org/pdf/2312.11750v1) | 2023-12-20 | 按 Transformer 阶段的跨 die 流量筛配置，再在仿真中检验局部瓶颈；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 异构 Kernel Placement](../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置) |
| [Instruction Curation v1](https://arxiv.org/html/2312.11508v1) | 2023-12-20 | 分开扩展、多样性压缩与质量压缩，比较筛后训练集；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27/29 已分数据质量和训练预算，受测配方不生成固定顺序 |
| [VistaLLM v1](https://arxiv.org/html/2312.12423v1) | 2023-12-20 | 分开指令感知的视觉 token 选择与轮廓序列化，验证两处预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视觉输入与轮廓编码的局部对照，不重复 Ch23 |
| [FLAP v1 当窗评估](https://arxiv.org/html/2312.11983v1) | 2023-12-20 | 同窗论文补足窗前技术说明未含的质量与吞吐反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体硬件/档位实证，不重计机制或改 Ch52 |
| [Second-order Parameterization v1](https://arxiv.org/html/2312.12226v1) | 2023-12-20 | 阻尼须随层别和宽度匹配，不能只转移标量学习率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限模型与超参网格，不把配置迁移视为收敛保证 |
| [ACCL+ v1](https://arxiv.org/html/2312.11742v1) | 2023-12-20 | 同一 collective 需按数据驻留比较直连与主机转发；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具名 RDMA/FPGA 路径实测，不作 GPU 或产品扩展结论 |
| [CogVLM #221 CLI 纯文本入口](https://github.com/zai-org/CogVLM/pull/221) | 2023-12-20 | 同一 demo 增无图输入分支，模板和调用参数随输入改变；1 + 1 + 2 = 4 | 深入完成 | 仅报告：CLI 的确版兼容事实，非模型能力或运行验证 |

本窗精确版本修订：FP8-LM v2、H2O v3，按受影响结论审阅，不重复评分或重计首发。

## 4. 证据与知识整合

### [Avoiding Data Contamination in Language Model Evaluation v1](https://arxiv.org/html/2312.12343v1)

构造章节与图 1：近期 arXiv、BBC、GitHub 文本提取目标信息，构造问句并替换可直接抄写的答案区域；评测切片是 2023 年 7 月首周，表 2 为生成全集，实验抽取 3,000 条而非表中所有记录。污染对照用早期与新 Wikipedia 参考、等长输入 PPL 和 GPT-4 续写重合。领域、文本风格、题型与采样可改变 PPL，不以较少记忆信号证明零暴露。人评（表 3）在 200 个文档中的 783 题，由五名标注员、每题至少三次评分，分别诊断生成答案不忠实、遮去后不可答、遮去后仍能复制三类问题。Ch66 保留污染传感器、时间切分与 Unknown，实际新增刷新题目时将来源时钟与忠实度/可答性/不可照抄分开验的规则；不说原流水线已上线三道过滤，也不把人评当未污染证明。[独立写后](../_sources/daily-20231221/BOOKS_POST.md)通过。

### [LLM in a flash v1](https://arxiv.org/html/2312.11514v1)

§2–4：Flash 既受总字节约束也受小随机读吞吐约束。窗口内保留曾激活的 FFN 神经元权重以免回读；把同一神经元在上、下投影中的两段权重相邻存放，提高连续读取粒度。表 2 的 OPT 6.7B、16-bit、M1 Max、6.5 GB DRAM 对照中，Flash→DRAM 搬运量均显示为 0.2 GB，合包 I/O 从 164 ms 到 87 ms；既非逐字节相等，也不是全请求收益。按共同激活打包反会重复搬运热门神经元，§3.2 未得到预期收益。§4.2 的 Falcon 7B 是 Relufied，不是任意稠密模型。[`INFER-GPU-MEMORY`（Ch54）](../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级) 已实际整合读粒度和重复搬运的反例，保留相邻 token 复用与其他分支；不从该表补造批大小、并发或 SLO。[独立写后](../_sources/daily-20231221/BOOKS_POST.md)通过。

### [vTrain v1](https://arxiv.org/html/2312.12391v1)

§III–IV、图 9：从框架 trace 的算子图降到任务图，测量算子/collective 时间，再按依赖与设备映射估计每步训练用时。验证是 FP16；单节点 8 GPU 与多节点 512 A100 分开，作者报平均绝对百分比误差 19.66% 与 14.88%；后者基于 116 个测点、带宽系数按所测设置扫描，不能把调好系数后的误差当外部验证。§V-B 的调度是合成 trace，不是部署 A/B；模型质量、失败重试与全寿命费用不由步时替代。Ch36「拓扑映射为什么不能事后处理」已有 profiling 与带宽模型只提候选、目标集群的步时/尾部/恢复/收敛再验收；vTrain 为已有原则的有限逐步仿真实例，不要求新写。

### [An Adaptive Placement and Parallelism Framework for Accelerating RLHF Training v1](https://arxiv.org/html/2312.11819v1)

§V–VI：传统 flattening 将角色摊到同一设备群。Interleaving 改变角色/副本的资源重叠；Separation 让生成与训练阶段使用不同资源和并行计划，代价不是消失而是转到角色间交换及资源均衡。表 I 的 7B 对照改变可用 batch，部分较大模型对照的共同 ZeRO-3 配置下，interleave 角色方案改变跨节点 AllGather；两项不合并成单一收益。表 IV–V 中 trlX 组为对齐 actor/critic 共享而调整被放置角色，且未作 Separation 的同口径比较；4×8、13B 的 Interleaving 46.16 samples/s 反低于 Flattening 的 46.81，不引申为总优。只采用有限实验的方向，服务并发、SLO 不适用。Ch36「Rollout 与 Update Pool」已有分池与不固定分池的模型依赖联合规划、GPU/互连、重分片和同步关键路径对照；本项保留早期实例，不宣称更改该论点。

### [SIFT v1](https://arxiv.org/html/2312.11875v1)

§4.1 / Fig. 3：首批梯度选定坐标，后续保同一组以复用 Adam 历史，固定 top 1% 不等每步重选；随机初始化时信息损失更大。§4.2 的 hook 先取得本次算出的梯度才索引选中坐标，省持久 grad/optimizer state，不省所有 backward 计算和临时张量。在 Llama 7B、BF16 模型／FP32 AdamW、2048 长度、batch 1、5% 更新、不启用梯度 checkpointing 的 Table 1，账上 optimizer 50.21 → 2.51、activation 35.72 不变；Table 2 的 RoBERTa-large GLUE 平均与作为文献数值的 0.8M LoRA 同为 88.6，不宣称等实现成本或全面赢。固定已有参数坐标是低秩增量的不同选项；局部配置不足以改变现有适配与全量张量生命周期的通用判断，保报告。

### [ConsistentEE v1](https://arxiv.org/html/2312.11882v1)

用当前停止策略暴露内层分类器实际会接到的样本，同时按样本在多深层稳定正确的信号调整节省深度的激励。训练交替冻结 policy 和 backbone/分类头；推理用停止概率阈值。Table 3 的 BERT-Base dev 均分 86.4，作者变体 86.9 配约 34% 少层，另有 85.8 配约 51% 少层，非同一个工作点。分类少层不等服务时延；LLaMA 7B/13B 的 Alpaca→Dolly 生成为另一协议，早退 token 在更深层使用复制隐藏态近似，并非 exact KV 一致；既无并发 batch 和尾延迟，也不推等输出。作为此模型/任务的策略例，仅报告。

### [ADε v1](https://arxiv.org/html/2312.12275v1)

用一个固定示范策略，通过逐段降低执行时的动作噪声产生可模仿的学习顺序，而不必先保存某 RL 算法的真实参数进化史。`Experiments` 中 Dark Room / Dark Key-to-Door 的多任务评估分别测 16 / 200 个测试任务，最后仍注入 0.5 噪声的另组用已知最优演示策略人为模拟次优。在其 Figure 1 比较中，两环境分别 6.36→14.08、1.0→1.69，第二项不支持题摘所称普遍翻倍。短上下文能容多回合、观测不直接暴露目标、可重复采样的网格环境是范围：不证任意次优数据、未知动力学或真实机器人控制，亦无等端到端制备预算，不改 Books。

### [MoCLE v1](https://arxiv.org/html/2312.12379v1)

§3 将视觉语言指令分簇并用此监督稀疏适配器分派；通用 expert 另接共享能力，不以测试时簇识别一定准确为前提。§4.4 Table 2 在 InstructBLIP/Vicuna-7B 的 VSR 上，单 LoRA rank 64 是 62.6，只有簇适配器 58.9，加入通用 expert 到 64.7；Table 3 改为选择第二大 gate 不是相同共享职责。固定与路由的模型配置、实际激活量及通用支路一起影响费用和质量，不从 VSR 单格证明消除任务冲突、更换视觉骨干仍等效或等成本。已有适配器分工主线，本组受限对照仅报告。

### [FP8-LM v2 修订](https://arxiv.org/html/2310.18313v2)

对比 [v1 §3.2.2 Table 5](https://arxiv.org/html/2310.18313v1#S3.SS2)：确版 v2 更正/替换了 H100 80GB 系统测量。例如 GPT-175B、TP8/PP4/DP4、microbatch 1，作者 FP8 v1 对 BF16 为 24.3 对 22.5 samples/s（约 +8%），v2 为 27.1 对 22.4（约 +21%）；v2 仍低于等 microbatch TE 的 28.7，但显存 40.3 GB 对 TE 69.6 GB。39.3 samples/s 是 microbatch 4，不是同预算加速；权重相关通信 8.2 对 23.4 GB 也不等总通信。Table 6/ Fig. 8 新列 BF16 master weight 对照，BF16 master 略逊带缩放 FP16 的训练损失曲线，全 FP8 的二阶矩分支仍出现发散；小模型消融不等 175B 收敛。按具体表回收版本数字，保训练计算、通信及累计状态精度分责，不从数字更正新增长期 Books 主张。

### [H2O v3 修订](https://arxiv.org/html/2306.14048v3#A3.SS1)

[v2](https://arxiv.org/html/2306.14048v2)的 C.1 已有定性例，v3 增补 LLaMA-7B 在 100 个 XSUM 随机提示、等长度生成的 Self-BLEU：full .0057、H2O .0051、仅最近 KV 的 local .0436。量尺是表面多样性，不是事实性、任务正确率或差值显著性。v3 C.3/4/7/9 补充的边界：0/1-shot 有任务需 30–40% KV，并非统一 20%；Fig. 9 多文档对照受证据位置、selector 和预算约束；Table 10 的 5/10-shot 是另一人口，Table 11 的 SpAtten 另比较跨层/头聚合。作为反侧，OPT-30B Winogrande 单用重项 47.36 反低于只用 local 49.17、联合 69.06 已见 v2 正文，v3 只是移入 C.6/Table 9，不算新增。不能拼为同预算通用质量结论；原重项保留机制不重计，已有 KV 丢弃/回归边界不因这些局部证据更改。

### [VideoPoet 团队技术发布](https://web.archive.org/web/20231219235708id_/https://blog.research.google/2023/12/videopoet-large-language-model-for-zero.html)

原 Blogger 作者区时间为 12-19 13:08 PST，即 12-20 05:08 BJT。技术说明与任务图展示将 MAGVIT-v2 图/视频和 SoundStream 音频接到同一自回归主干，以任务标记和模态边界确定前缀和生成目标；迁站版裸日期不用来判断窗口。编辑的深度/光流先在模型外计算，视频转音频示例先生成短视频再进行条件配音，不是所有媒体一步同步出结果。续写只回喂近一秒；博客的人评分别询问提示忠实度和运动趣味，不能将示例拼接或这两个偏好问题当作长程一致性、真实运动或同成本性能证明。

稍后 [arXiv v1 §§3–5、表 2](https://arxiv.org/html/2312.14125v1)用于解释而非倒填发布日期：文本由冻结 T5-XL 产生前缀嵌入，音视频码位不同；高分辨率另用非自回归超分，不能按主干次数计算全链成本。300M、300k 步的 ALL 与 NO T2I 配方对照中，MSR-VTT CLIPSIM .235→.240，而 SSv2 补全 FVD 95→127、外扩 389→636（均越低越好）；任务均匀采样会随任务数改变单任务见量，这不是只切换一种训练信号的隔离实验，8B 全数据也不与这组同预算。基于 [Ch24 的跨模态成本分工](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#文本图像和视频为何不能共享一套性能结论)与长视频的独立验收，保留该早期任务序列个案，不新写 Books。

### [千帆 prompt_token 用量边界](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)

官方 2023 年 12 月日志只有 12-20 的这一条声称，当日启用文心 API 中 `function` 与 `system` 输入的 token 计费；同日两条模型调优文档属于另一个接入信号，不证明模型新发。原[计费细则](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Wlqatm587)目前跳到现代千帆首页，HTTP 200 不是旧条款已恢复。最小结论是不能只用用户可见对话的 tokens 代替该版 API 账单输入；不据此外推分词、字段序列化、缓存折扣、单价或每个调用回执。[Ch70 推理成本](../../../../books/part-06-ai-infrastructure/70-cost.md#推理成本)已有字段定义、逻辑输入与实际账单分责，保历史版本例，不改书。

### [TensorRT-LLM v0.7.0：LLaMA LoRA](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0)

官方发行 12-20 08:38:28Z，tag 指 `59f41c067d54`。[v0.6.1 根说明](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.6.1/README.md#change-log)已支持 GPT 的 Python LoRA preview，不重计首次 LoRA。[v0.7.0 LLaMA 示例](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/examples/llama/README.md#run-llama-with-lora)的 `build.py` 在 adapter 配置有效时取其 vocab size，[确版 `weight.py`](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/examples/llama/weight.py#L273)另在对应权重存在时替换 embedding 或 lm_head。运行时同一 engine 与 tokenizer 下，[生成器](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/tensorrt_llm/runtime/generation.py#L1156)对 UID `-1` 将插件的 LoRA rank 置零；这不是重建 engine、恢复底座词表或身份，也不等于所有 adapter 都改 embedding/head。未构建或跑 GPU，不证输出等同、热切换、精度或性能。[Ch49 的 Build-time 与 Runtime-time](../../../../books/part-05-inference-system/49-tensorrt-llm.md#build-time-与-runtime-time)已要求绑定 tokenizer、结构改写及运行时身份，此版仅报告。

### [Anthropic Python SDK 0.8.0](https://pypi.org/pypi/anthropic/0.8.0/json)

以 PyPI wheel 上传 `2023-12-19T16:30:51.541686Z`（BJT 12-20 00:30）记一个发布事件，取实包并校验 SHA-256。对照 [0.7.8 wheel](https://pypi.org/pypi/anthropic/0.7.8/json) 的 `/v1/complete` 字符串 prompt；0.8.0 仍保旧接口，新 `resources/beta/messages.py` 传有序、带角色的 `messages`、`max_tokens` 到 `/v1/messages`，加默认可覆盖的 beta header。[同期旧官宣](https://web.archive.org/web/20231220034942id_/https://www.anthropic.com/index/expanded-legal-protections-api-improvements)把函数调用列为后续项，不从结构化消息倒推出工具执行或账户普遍已启用。header 日期不充发布时间，宣传与制品不双计；未安装、未访问线上端点。Books 已有消息协议与工具运行分责，单独保留这一确版事实。[三项工程独立复核](../_sources/daily-20231221/EVIDENCE_RELEASE_EXACT.md)。

### [Correlation Grouping v1](https://arxiv.org/html/2312.11488v1)

同期 New #10。§4.3–4.6 以应用声明的 correlation key 把同次工作流需要共同消费的对象和触发请求送同 shard；对照固定模型加载在本地且关掉独立调度策略，不把差异归到模型远程拉取。Fig. 4 单 shard 无收益；Fig. 6 同簇三客户端，三阶段 3/5/5 shards、每 shard 一节点，关闭应用缓存时随机放置约 6.7 FPS，低于 7.5 FPS 输入，积队列导致中位超过 58 秒，非网络 RTT。Fig. 7 的写复制先于触发，会增加等待；另一个 Azure 手拆部署失去部分伸缩性，不同环境不合倍率。[早期 Cascade](https://arxiv.org/html/2311.17329v1)已给通用 shard 与 home-node 本地性；不重计平台，只报告同工作流放置的具名对照。

### [Heterogeneous Chiplet Transformer v1](https://arxiv.org/pdf/2312.11750v1)

同期 New #125。§§3.3、4.1 的 A40 轨迹是给配置筛选与建模定工作负载，不是在 A40 上跑新芯粒。候选以互连利用均值和标准差筛选，再用 BookSim2 与 NeuroSim 分别估互连和 ReRAM；Fig. 4–5 在所模拟配置中即使用 3D 仍有序列较长时的 embedding DRAM→MC 瓶颈。§4.3 对手改造成同类 chiplet 并再优化，不是原系统实测；器件参数与轨迹样本限制比较，不采 v1 对 Llama2-7B 的 MQA 名称、不借后版结果。Ch49 已以依赖图和实际搬运决定异构放置，而非各算子独立打分；这组仿真不支持再写通用硬件效率结论。

### [Instruction Curation v1](https://arxiv.org/html/2312.11508v1)

同期 New #22。§4.4 的代码 T3 先由 20k 扩到 60k，再按多样性压到 12k、按质量压到 10k；HumanEval pass@1（按表记）为 .4091/.5342/.5412/.5503。T4 的 NLU 是 25k→100k→20k→15k，任务和底座不同；不合两表数据预算。同大小随机样本对照支持受测筛选，不把阶段间的样本来源、长度和训练曝光变化都归于单一筛选器。候选扩展、选择和最终训练均有开销；不从最后集较小推总成本较低。Ch27/29 已分数据质量与训练预算，不写普适制备顺序。

### [VistaLLM v1](https://arxiv.org/html/2312.12423v1)

同期 New #408。§3 里指令引导 tokenizer 处理多图视觉输入，轮廓梯度采样处理输出 mask 的几何表达，不合成一个机制。§5.4/T9：iCoSeg J 移除 tokenizer 89.7、去掉其预训练 94.8、全法 95.1。§3 的 RefCOCO 验证集用同 32 点重建原标注，梯度采样 97.26 对均匀 94.70 mIoU，属于编码保真上限，不是部署预测；通用/知识问答仍有 GPT-4V 反侧，多任务训练数据变化不能用本消融全归因。只报告受测输入与输出边界。

### [FLAP v1 当窗评估](https://arxiv.org/html/2312.11983v1)

同期 New #248；窗前公共推送的确版树只有四文件，图已公开结构评分、搜索与补偿，不能称当窗机制或实现首发。新采用的是当窗 v1 T1–4 的评估：T4 的 LLaMA-7B / A100-40G 原 25.84、20% 档 33.90、50% 档 42.88 token/s（约 +31%/+66%，正文交换两档，不采）。另在 T1 的 WikiText2，PPL 12.62→14.62/31.80；T2 七项平均 63.25→62.08/50.37。有质量反退，但这些条件不可拼成固定精度、同 SLO 的生产速度；无需重训不等于不需校准。仅报告这次有界评价，不扩写 Ch52。

### [Second-order Parameterization v1](https://arxiv.org/html/2312.12226v1)

New #337。§§4.1–4.2、5.2–5.3 的命题是二阶曲率近似下稳定的逐层参数化，而不是原样复用所有超参。K-FAC 默认阻尼迹比例在隐藏层相容、输入输出层不相容；改重标阻尼后检验跨宽度迁移，Shampoo 的谱尺度阻尼则不直接套 K-FAC 改法。Fig. 6 是 1,024 样本的受测迁移，Fig. 7 另看全量 FashionMNIST 三层 CNN 的阻尼；附录 F.3 的 ImageNet ResNet50 同网格最优均在 .2，宽度倍率 2 时 .2 为 78.79、.4 只 47.64。只支持受测范围内的迁移反侧，不证明任意架构、序列训练稳定或 LLM 二阶预条件器划算。额外曲率状态、求逆、更新和完整回归仍计成本；Ch28 不新增通用超参规则。

### [ACCL+ v1](https://arxiv.org/html/2312.11742v1)

New #123。2021 年前代 TCP 原型不重计；本窗 §§3–5 纳入 RDMA 与设备内流式路径、受支持基本操作组合出新 collective 时不必重综合。Figs. 10–11 分开数据原驻 8 张 Alveo-U55C 的 F2F 与 CPU 内存的 H2H，100 Gb/s，微基准每点平均 250 次。卡间直连避开先搬 CPU 再走软件 MPI；主机数据改经 FPGA 后，broadcast/gather 有利而 reduce/all-to-all 可输 MPI。Fig. 13 的 TCP/XRT 路径还付主机缓冲拷贝，不能把这项开销推广给 RDMA。ETH [正式库元数据](https://www.research-collection.ethz.ch/server/api/core/items/22f9bdc8-6aa8-46de-aceb-11182bd29a7f) 的 12-18 issued 字段不证明早于 arXiv 公告公开：可用、入库字段是 2024-01-15。Ch36 已按语义、拓扑和实际搬运分别选择，不以此增加所有卸载都快的规则；不宣称 LLM 端到端或现代设备结果。

### [CogVLM #221 CLI 纯文本入口](https://github.com/zai-org/CogVLM/pull/221)

官方合入 `13901b7d7466`，12-20 03:43:25Z；[最终净 diff](https://github.com/zai-org/CogVLM/pull/221.diff)只改 `basic_demo/cli_demo_hf.py`。空路径走 `template_version='base'` 并传 `images=None`，非空仍读 RGB；文本后续轮次由 demo 拼接历史，旧图片提示的 `stop` 退出分支被删除。它改变输入、历史和退出的局部合同，不代表工件更新、受服务 API 支持、模型纯文本能力提高或多轮一致性已实测。只报确版兼容。

## 5. 缺口与下一步

- **终筛差额已处置**：[末批三项确版](../_sources/daily-20231221/CALIBRATION_LAST_THREE.md)及[终验发现的四处定点](../_sources/daily-20231221/TERMINAL_REVIEW.md#本轮发现的可执行差额)均已回核。#337/#123 只报告有限对照；CogVLM #221 以 CLI 兼容收入，Qwen-VL 四个 README 确版作代表排除。细节见[定点收口](../_sources/daily-20231221/SCREENING.md#独立终验发现的四处定点收口)。不把未抽读的宽榜标题视为零或逐项待办。
- **本窗终态保留项**：不用于正面证据、Books 或无遗漏判断。#394 ICPC 窗前提交不是公开推送，只接受能绑定确版的历史公开事件或新证据；#213 Colfax 已见日期更早的机构文章和附件，保留首字节稿/版差限制，仅在原快照能给本窗独立增量时定点重开。[arXiv 原始记账](../_sources/daily-20231221/SCREENING.md#小批送审与有证处置)。DMD 的已证 arXiv 公告归下一来源窗，不从目录日期反推本窗正文。
- **本窗终态保留项（机构）**：§2 的当期机构原目录缺失、产品旁证、Seed API 返回计数无实体和混元按指示暂停，均不用于正面证据、Books 或无遗漏判断；只有补到具名同期原件/可枚举的当日原目录，或混元由用户恢复时才定点补查。千帆精确账目还缺可绑定该版的原始响应/历史细则；不作费率或运行推断。[三项工程发布独核](../_sources/daily-20231221/EVIDENCE_RELEASE_EXACT.md)支持实际收入的有限事实，不据此扩大覆盖。
- [分批独立证据](../_sources/daily-20231221/EVIDENCE_RECHECK.md)已含 VideoPoet，H2O 已回填旧反侧归属；[实际 Books 写后](../_sources/daily-20231221/BOOKS_POST.md)确认 Ch66、Ch54 均已通过。Ch54 已移除原表 2 未披露的序列限定；本作者不改共享文件、不签日级。

## 6. 复核

复核者：12-16～12-20 日期隔离作者（非本日报作者），与主对话分批复核。

结论：通过

独立复取同日公告前旧榜和午后新榜，复用右缘原榜，按日期、来源与排除原因分层抽查五个具名材料和四个范围/贡献样本；未逐篇核验 715 个榜位。发现并回核 #337、#123、CogVLM #221 与 Qwen-VL 文档四处差额；Moonshot 三仓只关闭具名日切范围。核对 §3 的 20 个正式条目加两项重要修订，与 §4 的 22 个证据段一致，均归 2023-12-20 BJT。复用[分批独立证据](../_sources/daily-20231221/EVIDENCE_RECHECK.md)、[工程独查](../_sources/daily-20231221/EVIDENCE_RELEASE_EXACT.md)、[末批确版](../_sources/daily-20231221/CALIBRATION_LAST_THREE.md)及[两处 Books 实际写后](../_sources/daily-20231221/BOOKS_POST.md)。FLAP 只计已核评估，不重计窗前机制；§5 外部缺档不用于正面证据、Books 或无遗漏断言，并保留定点重开条件。详见[独立终核](../_sources/daily-20231221/TERMINAL_REVIEW.md)。V3 校验及本地链接检查通过；未运行实验。
