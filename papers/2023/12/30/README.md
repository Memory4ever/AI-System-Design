# Daily Research — 2023-12-30

**规范：** V3
**窗口：** 2023-12-29 ～ 2023-12-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:38:07+08:00

## 1. 结论

已恢复当窗 CS 日榜。首批 13 篇与右界 11 篇新增候选均经确版独立复核；三项重要修订不重计家族分数。ChatGLM3 demo 与千帆格式参数只作确版接口事实。Ch28 一处已独立写后；TinyGPT-V 已对照早期制品和 v1 确版证据后排除。非作者日级复核通过，未恢复入口见 §5。

## 2. 来源覆盖

实际入口和停止点见 [发现记录](../_sources/daily-20231230/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 12-27、12-31 两真回放各 21 个同集合文章路由；本窗 RSS 无匹配 | 受阻 | 无本日目录；两侧相同不能否定短时发布或其他通道 |
| SRC-ANTHROPIC | 现行 Research 可读，12-28～31 指定 exact CDX 复取 200 空 | 受阻 | 本窗 Research 日档仍缺 |
| SRC-GOOGLE-AI | 12 月 Blog 共 12 篇、DeepMind Publications 第 7 页越过两侧，两个旧 Research 的 exact CDX 200 空 | 受阻 | 可读博客不是历史论文日档 |
| SRC-META-AI | 现目录第 9 页、12-11 Audiobox 技术追加；旧 Research/Blog exact CDX 200 空 | 受阻 | 无完整同期研究索引 |
| SRC-QWEN | 12-28～30 加宽主支日切和 72B-Chat 工件；主仓两项均 12-28，VL 支线空 | 受阻 | 确版切片不替旧官博日档 |
| SRC-DEEPSEEK | Coder 窗内五项为改表和图件，LLM 主支与两模型卡切片无本窗变动；PAL-Math 改表已独核 | 受阻 | 仅支持文档订正，不支持重跑或模型改进；历史 Research 缺 |
| SRC-MOONSHOT | 当前 Blog 与 GitHub；12-28T09:10:42Z 旧官网真回放在窗前且仅 JS 壳 | 受阻 | 缺本窗可读技术日档 |
| SRC-TENCENT-HUNYUAN | 维持暂停 | 受阻 | 不恢复暂停来源 |
| SRC-ZAI | ChatGLM3 #669/#670 [独立证据](../_sources/daily-20231230/RELEASE_REVIEW.md)；同窗 #665 为拼写订正，CogVLM 分支无项 | 受阻 | 已审具名交付，历史 Research 日档缺 |
| SRC-BYTEDANCE-SEED | US 年份 API 11/12、博客 type=2 空，只证返回子集 | 受阻 | 差额条目与同期 CN/博客目录 |
| SRC-BAIDU-ERNIE | 千帆 12-29 response_format 独立已核；ERNIE develop 无项、博客 exact CDX 复取 200 空 | 受阻 | 历史 Research 独立于千帆产品表 |
| SRC-XIAOMI-MIMO | 小米官方里程碑 MiMo 首个推理模型为 2025-04 | 不适用 | 本窗尚无此来源 |
| SRC-MINIMAX | 现中英文 Blog、旧中文目录 exact CDX 200 空，发行人历史有 2024-01 abab6 邻项 | 受阻 | 月级记录不补本日技术档 |
| SRC-ARXIV | 两份当窗实榜同序至 754；2 页 1078 个 DOI；11 个新增确版、TinyGPT-V 反侧、3 个重要修订及 A-SDM v2 撤回均已独立核 | 已检查 | 覆盖限约定主题与分层抽核，不是全榜逐篇或全分类穷举 |
| SRC-OPENREVIEW | #478 官方论坛/接口访问挑战，改以会方公开 main 推送绑定 14 页同核心早正文 | 已检查 | 只关闭该具名首发，不以此代整个会场 |

## 3. 候选与判断

首批 13 项 New 与两项接口变更已[校准](../_sources/daily-20231230/CALIBRATION.md)且均有确版证据。Cross #478 恢复到会方同核心早稿，不重列。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BOSS](https://arxiv.org/html/2312.16414v1) | 2023-12-29 | 将固定 NFE 的时间网格和速度场直线化分成两层决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已有网格、场与求值成本分层 |
| [SuperServe](https://arxiv.org/html/2312.16733v1) | 2023-12-29 | 在共享权重子网与 batch 构型之间用最紧 deadline 的余量选档；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch56 现有时限 budget 优先，保图像 DNN 限例 |
| [Spike No More](https://arxiv.org/html/2312.16903v1) | 2023-12-29 | 分开残差放大与浅层归一化放大，结合两项稳定设计；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)，[独立写后通过](../_sources/daily-20231230/BOOKS_POST.md) |
| [MoE Inference with Offloading](https://arxiv.org/html/2312.17238v1) | 2023-12-29 | 分层专家复用和预取加混合量化缓解低显存逐 token I/O；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#moe-expert-staging-可以消费时序与跨层激活相关性) |
| [ChatGLM3 #669/#670](https://github.com/zai-org/ChatGLM3/commit/26fd71412dbb9630268cb2f95080b1ea4b28b812) | 2023-12-29 | 将可选工具列表接入原参考请求／提示与解析路径；1 + 2 + 1 = 4 | 深入完成 | 仅报告：`AGENT-TOOL-CALLING` 已区分提案、授权和执行 |
| [千帆 response_format](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) | 2023-12-29 | 允许 ERNIE 3.5/4.0 调用方指定响应格式；1 + 2 + 1 = 4 | 深入完成 | 仅报告：`PLATFORM-GATEWAY` 已区分字段与语义 |
| [ManipLLM](https://arxiv.org/html/2312.16217v1) | 2023-12-29 | 将局部可操作区域、位姿与闭环操作拆开监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已区分视觉证据、动作接口与实体回验 |
| [Causal Representations of Space](https://arxiv.org/html/2312.16257v1) | 2023-12-29 | 把隐状态读出和定向干预分开，约束空间表示命题；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄 intervention 不足以声称真实空间理解 |
| [Cloud-Device Collaborative Learning](https://arxiv.org/html/2312.16279v1) | 2023-12-29 | 端侧按不确定性筛输入，云侧蒸馏小更新再下发；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有端云分层已区分带宽、时延与更新验证 |
| [Task Contamination](https://arxiv.org/html/2312.16337v1) | 2023-12-29 | 任务暴露的证据不能用单个测试样本或模型截止日独断；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch66 已分开污染、评估人口和性能归因，保防御测量 |
| [PanGu-Draw](https://arxiv.org/html/2312.16486v1) | 2023-12-29 | 结构和纹理按去噪阶段承担不同数据与训练预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 既有条件、结构、解码的责任，未分离所有处置收益 |
| [In-Context Majority Label Bias](https://arxiv.org/html/2312.16549v1) | 2023-12-29 | 扫示例标签先验，检验最优配置附近的鲁棒性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已有评价人口和协议，不写通用纠偏规则 |
| [I2V-Adapter](https://arxiv.org/html/2312.16693v1) | 2023-12-29 | 给已有视频生成器增加显式未加噪首帧读取分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 现有输入条件与时序模型分工 |
| [Gradient-based Planning with World Models](https://arxiv.org/html/2312.17227v1) | 2023-12-29 | 在可微 rollout 上优化候选，冻结 policy 可再作初值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 已分开想象搜索、真实反馈和代价 |
| [The LLM Surgeon](https://arxiv.org/html/2312.17244v1) | 2023-12-29 | 分块曲率、全局稀疏分配和重新估计约束分轮剪枝；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已分开重建预算和稀疏产物执行，无新部署保证 |
| [SwapMoE v2](https://arxiv.org/html/2308.15030v2#S3) | 2023-12-29 | 重要修订：收束为驻留专家重选，把加载与计算画像分项并增设备实证；不重复评分 | 深入完成 | 仅报告：Ch54 有路由是否改变的取舍，v2 保设备/任务反侧 |
| [Math-Shepherd v2](https://arxiv.org/html/2312.08935v2#S3.SS5) | 2023-12-29 | 重要修订：由生成后步骤评分增加步骤末奖励的 PPO，分开 greedy 与验证；不重复评分 | 深入完成 | 仅报告：Ch31/32 已区分过程评分、策略更新与搜索 |
| [Conformal Risk Control v3 定理勘误](https://arxiv.org/html/2302.03791v3#A6) | 2023-12-29 | 重要修订：最优性收窄为一条固定仿射线的可行点；不重复评分 | 深入完成 | 仅报告：纠正命题范围，未引入新算法或新实验保证 |
| [MobileVLM](https://arxiv.org/html/2312.16886v1) | 2023-12-29 | 用小语言骨干和视觉 token 压缩换板端资源，分语言与整管线核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/49 已区分视觉证据、投影和低比特执行 |
| [Unified-IO 2](https://arxiv.org/html/2312.17172v1) | 2023-12-29 | 统一 I/O 时保留模态 codec 和目标，另在主干边界动态 packing；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/27 已分开模态载荷与实际有效监督 |
| [LISA++](https://arxiv.org/html/2312.17240v1) | 2023-12-29 | 增同类实例掩码配对与对话中的输出指代，区别旧 LISA 机制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已区分定位载荷、指代与可靠消费 |
| [IP-RLDF](https://arxiv.org/html/2312.16204v1) | 2023-12-29 | 在有错配的图像上改文本监督再迭代训练，不只是调整奖励值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已有条件监督与生成验证分工，未分离组合贡献 |
| [LLM Factoscope（元数据别名 Polygraph）](https://arxiv.org/pdf/2312.16374v1) | 2023-12-29 | 将内部生成轨迹作为受带标签支持集约束的事实性代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已区分代理量尺和外部事实验收 |
| [Tabular Understanding](https://arxiv.org/html/2312.16702v1) | 2023-12-29 | 表结构归一须保问题语义，文本和符号轨迹组合另计调用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 既有固定输入、量尺及回归协议 |
| [Experiential Co-Learning](https://arxiv.org/html/2312.17025v1) | 2023-12-29 | 固定良性任务对比跨任务轨迹复用与每次重新探索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch81 已分开历史证据、验收与授权 |
| [Reason about Reasoning](https://arxiv.org/html/2312.17080v1) | 2023-12-29 | 同一错解分别验发现、定位与解释，不以正确终答替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已区分过程、代理与最终任务 |
| [SimulateBench](https://arxiv.org/html/2312.17115v1) | 2023-12-29 | 给画像的一致性和画像改变后的相对波动独立读数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已有处理、标注与人口边界，不代人类研究 |
| [Grounding-Prompter](https://arxiv.org/html/2312.17117v1) | 2023-12-29 | 把视听证据先文本化，再用多尺度描述预测视频时间区间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分开载荷、时钟与事实验证 |
| [LLoVi](https://arxiv.org/html/2312.17235v1) | 2023-12-29 | 分离短片证据产生与长程问答，留字幕质量的上游反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分开派生载荷与独立观察 |

## 4. 证据与知识整合

### [BOSS](https://arxiv.org/html/2312.16414v1)

确版 §§3.1–3.3、4–5、Fig. 1–3：用密集 Euler 参考轨迹估图边的跨度误差，给固定低 NFE 用动态规划选时间节点，再在已选区间微调速度场。网络改动、离散节点选择与参考轨迹制备是三笔账；离散代价最小不等于对真实连续 ODE 或未知数据全局最优。CIFAR 与 CelebA-HQ、LSUN、AFHQ 的生成对照按 NFE/FID 读，不将参考轨迹、训练和实测墙钟省略后宣布整体加速。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#flow-matching先指定概率路径再学习移动方向)已有场和求解器分责。

### [SuperServe](https://arxiv.org/html/2312.16733v1)

确版 §§3–5、[附录 A–B](https://arxiv.org/html/2312.16733v1#A1)：`LayerSelect`／`WeightSlice` 共享 OFA 权重，但仅切换子网会因归一化统计不匹配而掉精度；SubnetNorm 单独物化各子网统计，故不能把所有状态都算共享。SlackFit 按最早到期请求的余量选延时桶，再取该桶较大 batch。附录 B 的 MAF 图像分类流用 6×RTX 2080Ti、30 ms 请求 SLO、4,000 QPS；余量低于最小服务时间的请求不能服务，不能从分母扣去。不是全局 ILP 最优，也不忽略切换/调度。[Ch56 SLO 预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)已有先验资格再选速率，不外推生成式 token 约束。

### [Spike No More](https://arxiv.org/html/2312.16903v1)

确版 §§3–5、Figs. 2–7、T1/2 区分残差支路的输出放大和小方差进入 LayerNorm 的反向放大。前者用深度相关的残差初始化，在控制浅层输入后观察；后者固定 scaled initialization，再比较改变前向的 Embed LN／Scaled Embed 与仅削弱 embedding 参数梯度的 Embed Detach。24 层 Pre-LN 在 C4 上的对比随规模、学习率与任务变：T2 的 350M、LR 1e-4 时，Vanilla 比 Scaled Embed 的 WikiText/LAMBADA 困惑度更低；不与 1.7B 高 LR Vanilla 未完成混用。按[作者写前](../_sources/daily-20231230/BOOKS_PRE.md)，主对话已在 [Ch28](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题) OLMo 2 段后插入窄诊断，[实际独立写后](../_sources/daily-20231230/BOOKS_POST.md)核准此段和邻接；不授普遍消除 spike。

### [MoE Inference with Offloading](https://arxiv.org/html/2312.17238v1)

确版 §§3–4、Tables 1–2：观察跨 token 专家复用和跨层条件相关，用 per-layer LRU 及预测下一层专家预取，实取专家仍以 router 为准。Mixtral-8x7B-Instruct、OpenAssistant、batch 1，attention 4-bit HQQ、专家 2 或 3-bit；例如 RTX 3060 12GB 的 2-bit 组合约 2.278 tok/s、去预取 2.051，不能把压缩对质量的影响忽略，也不可与某些内存不同的 T4 档混合。A100 在实验中人为 offload，不是它的全驻留基线。Ch54 已明确 residency hint、router 权和成本联合验证，不改书。

### [ChatGLM3 #669/#670](https://github.com/zai-org/ChatGLM3/commit/26fd71412dbb9630268cb2f95080b1ea4b28b812)

采用[已完成的独立发布证据](../_sources/daily-20231230/RELEASE_REVIEW.md)：两 PR 于 BJT 15:24:09／15:35:00 合入，后者只补开头说明。服务端接收并消费 `tools`，仍用原 `function_call` 解析；`tool_choice=auto` 只见客户端，不证明服务器兑现或流式增量协议完整。未实跑，不声称行动已执行或获权。[Ch78](../../../../books/part-07-agent/78-tool-calling.md#从生成文本到环境转移)已有提案、准入和执行分工，不改书。

### [千帆 response_format](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)

[同一独立发布回执](../_sources/daily-20231230/RELEASE_REVIEW.md)核当月 12-29 API 行，只证 ERNIE 3.5／4.0 有指定内容格式的入参。旧说明未给首日支持值、错误语义、schema 保证或运行约束，移动端测试也不是对照。[Ch62 协议兼容](../../../../books/part-06-ai-infrastructure/62-gateway.md#入口状态的归属与协议兼容)已有格式与语义区分，历史发布不改书。

### [ManipLLM](https://arxiv.org/html/2312.16217v1)

§3–4、Fig. 2、Table 1：用 LLaMA-Adapter 接 RGB，以仿真所得可操作区域和成功操作位姿训练；接触位置／姿态预测、深度投影和闭环阻抗执行分开。测试适配另增加费用。主指标以部件位移阈值判成功，表中公开 baseline 限同划分与执行器的初始位移，作者长程另列；VoxPoser 对照只为开抽屉（14% vs 69%）。各结果不外推所有实体任务、可重现长程成功或物理安全。Ch26 已定义感知到动作边界。

### [Causal Representations of Space](https://arxiv.org/html/2312.16257v1)

§§3–6：给模型输入城市名称，用地理距离关联隐表示，再以 probe 和激活干预分辨「是否可读」与「是否影响输出」。§6.1 是另训国家分类器，可移动 logits 而不翻最终类别；§6.2 是 GPT-Neo 12 层、特定国家提示的首标签 token，正向影响小，反向破坏不排除同扰其他特征。Fig. 13 图注/正文疑不齐，不采精确提升。不能证明内部独立地图或通用空间推理。

### [Cloud-Device Collaborative Learning](https://arxiv.org/html/2312.16279v1)

§3.1–3.5：端侧按预测不确定度筛实例上行，云侧 teacher→student 后压缩相对基座的更新再下行。实际更新项不只 adapter，§4 还涉及 normalization、线性 bias、LoRA 和 Q-Former queries。Table 1 用 VQAv2→A-OKVQA 的 LLaMA-Adapter 7B/13B；多选和开放答案分开，COCO→NoCaps 是另一生成评价。证据不认证任意低比特融合、联机 P99、隐私或持续净收益。

### [Task Contamination](https://arxiv.org/html/2312.16337v1)

§§2–4、8–9：12 个开放或闭源模型，以训练数据时间与评测集发布年筛查，再与可获的数据证据及受控诊断交叉核对。年代相关有任务难度混杂；检不出不是未暴露，任务级迹象也不是该测试条目实际入训。作者报告的一项相关性并未识别污染对分数的因果幅度。只把它用于保守解释 few-shot 声明，不保诊断操作细节；[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)已有测试分布与污染控制，不改 Books。

### [PanGu-Draw](https://arxiv.org/html/2312.16486v1)

§§4–5：把结构形成和纹理细化分给分阶段生成器，低分辨率数据可作为结构路径的覆盖来源，不能替代高分辨率纹理。COCO Table 1 报 FID 7.99（其 CFG=2），COCO-CN Table 2 的 CFG=9 和人评各是不同口径。语料过滤、双语表示和训练分工一起变化；不能由跨模型表给出单独机制的净效应或匹配预算的通用节省。Ch24 已有条件与阶段分工。

### [In-Context Majority Label Bias](https://arxiv.org/html/2312.16549v1)

Proposed Setting、Fig. 2–3、Tables 1–2：扫示例类别比例，以相同任务的加权 F1 曲线及峰值附近的 RB@10 补充单点最优。在 BoolQ、RTE 与一个三分类任务上用不同示例数；不同模型族和规模不构成参数量的受控干预。曲线是对提示样本分布的敏感性，不证明换真实流量类别先验必得同方向，也不授权把平衡标签当通用最佳。仅保 Ch66 协议敏感性的版本例。

### [I2V-Adapter](https://arxiv.org/html/2312.16693v1)

§§3–4、Table 1：保原 T2I 与运动模块权重，在 self-attention 加新 query／输出分支，供其他帧读未加噪首帧；内容适配器仍参与，首帧不纳入 16 帧训练损失。表只取 MJHQ-30K 的 50 对；外观、运动和 warping 不互签，WarpingError 11.8388 高于 Pika 9.4587。额外训练及跨帧读取有费用，未证任意主干或时长兼容；Ch24 已有两种分工。

### [Gradient-based Planning with World Models](https://arxiv.org/html/2312.17227v1)

§§3–6 与 Tables 1–2：在世界模型的有限 rollout 中对动作候选做梯度更新、按奖励与价值评估后只提交首动作；已训练 policy 可作提案。DMControl 100k 的 10 测试回合／3 seed，Reacher 领先但 Walker 和 Cheetah 不领先；Fig. 3 另为 150k 对照，稀疏任务表另使用 500k 步预训练的 Dreamer，不能合并。搜索每步付费，任务结果不保真实系统稳定、安全或普遍省预算。[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout)已有闭环分工。

### [The LLM Surgeon](https://arxiv.org/html/2312.17244v1)

§§2.2、3.1–3.6 与 §4：分层 Fisher 块以 Kronecker 因子近似曲率，不计算全 Hessian；全局门槛分配不同层的稀疏度，分次剪枝再更新近似与保留权重。WikiText-2 用训练段 128×2048 token 校准，主要看 OPT／Llama2 的持出 PPL；作者报告较小幅度结构剪枝明显好于自身基线，但 50% 未优于同量级小模型，交错 LoRA 对大模型无可见收益。块间、省略的相关项与更新代价不能由 PPL 替代。Ch49 已区分稀疏表示、离线优化和后端真实节省；不推吞吐或上游因果。

### [SwapMoE v2](https://arxiv.org/html/2308.15030v2#S3)

同期 Replace #611，不重复计分。与 [v1 §5.3](https://arxiv.org/html/2308.15030v1#S5.SS3) 对读：旧版已可 exchange 遮罩／重选，另有 skip；v2 固化驻留专家重路由，明确先完成加载再切换，也把加载和计算分别纳入按层预算。T1 的 SwitchT-16 2.0 GiB 档相比原模型从 4.08 GiB/0.82 s/.24 变为 1.64 GiB/0.45 s/.21，非等质量；Jetson Nano/AGX、Swin、SwitchT/SAMSum 与 GPTSAN/日语维基不混为同负载，画像借部分测试人口且有档超预算。这条近似分支改变了 gate 支持集，绝不能用它证明同日报 Mixtral 保持原路由的 offload 无损或显存预算普适。

### [Math-Shepherd v2](https://arxiv.org/html/2312.08935v2#S3.SS5)

同期 Replace #707，不重复计分。[v1](https://arxiv.org/html/2312.08935v1)主要是生成后验证，[v2 §3.5](https://arxiv.org/html/2312.08935v2#S3.SS5)新增按步骤末分发奖励并用 PPO 更新生成器。T2 的 greedy Mistral-7B/MetaMATH，GSM8K/MATH 的 SFT 77.9/28.6、ORM-PPO 81.8/31.3、步骤 PPO 84.1/33.0；T3 的 MATH500 用 256 候选，步骤 PPO 后纯 PRM 41.1 低于纯自一致 42.3，联合才到 43.5。分开继续采样标注、训练与多生成验证，又不把自动步骤奖励当真值。[Ch31](../../../../books/part-04-training-system/31-rlhf.md#把终局反馈分解成过程信用)已有策略信用分配与评分器监督，保确版对照。

### [Conformal Risk Control v3 定理勘误](https://arxiv.org/html/2302.03791v3#A6)

同期 Replace #531，与 [v2 定理 3.3／式 (15)](https://arxiv.org/html/2302.03791v2#S3.Thmtheorem3) 对读。v2 把 argmin 写在全域 `Λ^d`；v3 固定偏移和逐坐标非负方向，只在该仿射线的允许点中优化平均区间长度。候选线的参数并未一律要求非负；风险约束才从每个候选沿同方向检查 `β≥0` 的后继点。附录 F 说明广域选择需要同时覆盖，但解释段第二个展示式仍把全称量词印在概率外，不作为统一概率界。作者称既刊算法和结果未变，v2 已有 20 次校准抽样，不能把附图当新增保证。只记确版勘误，不改 Books，不作医疗适用性判断。

### [MobileVLM](https://arxiv.org/html/2312.16886v1)

§§3、4.5/T5–6：在 336² 图像下 LDP 将视觉 token 从 576 压到 144，再交 MobileLLaMA；部署表仅以 4-bit 量化语言端，视觉 encoder/projector 保原精度。T6 的 1.4B MobileLLaMA 在 Snapdragon 888 CPU／Jetson Orin GPU 的自报生成约 21.54／65.27 tok/s；硬件不同，不作增益倍率或 TTFT。T5 纯语言输出 400 token，T6 另含 LLaVA 51 token 与其他配置 256，不能拼总时长倍率。实际权重发布独立于本文，未运行。

### [Unified-IO 2](https://arxiv.org/html/2312.17172v1)

§§3.1–3.4、App. B.3：输入/输出使用不同模态 codec 和表示头，主干共享 encoder-decoder；多模态混合去噪不表示一份质量门。Fig. 3 是改架构前多模态训练的不稳定性，改后 Q/K 归一与 resampler 的 scaled cosine 等联动，不能用 Fig. 4 给一种干预因果背书。动态 packing 在各模态独立编码之后、主干两侧完成打包和还原，限制不同样本互相读取。App. B.3 的约 4 倍是特定序列预算下的训练吞吐；例子是两个连续图像目标总长可能超过 1280，不泛化为音频也实测配对失败或推理提速。历史仓代码、项目页与 XXL 路径各自独立；只报告确版技术证据。

### [LISA++](https://arxiv.org/html/2312.17240v1)

[LISA v1](https://arxiv.org/html/2308.00692v1#S4.SS1)已有多轮示范及分割 token 的隐状态接口。论文 §3 的 LISA++ 增加同类个体间用预测和真值掩码的二分图配对，并以监督让掩码在回复正文中就近绑定。T2 的同类 7B 骨干 mAP 40.4→54.0 限该实例评估；T3 语义指标、对话定性例不能互签。训练集规模、512² 及 400 像素过滤限制外推小目标，旧图复用不等旧监督相同；不倒填后来数据集发布。

### [IP-RLDF](https://arxiv.org/html/2312.16204v1)

§§4–5/T1 先采样再对错配图像换文本标签，监测结果进入监督数据而不只是标量奖励；迭代会同时改变训练样本和预算。相对普通 RLDF，无重新标注与迭代的对照，SDv2(2) 的 VISOR 空间准确率高 15.22 个百分点，SDv2(1) 的 CLIP 分数却是 RLDF 更高；不称同预算的单因素收益或普遍图文对齐。检测、生成与重训全计。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)保留条件消费者及独立验证，这组局部对照不改书。

### [LLM Factoscope（元数据别名 Polygraph）](https://arxiv.org/pdf/2312.16374v1)

v1 §§3–4/T2–3 用有结构来源的人物／对象、关系、答案构造标签，用模型层间读数测事实性代理，判别依赖同协议带标签支持集。T2 96.1–98.3% 属作者的绑定架构与自建集；T3 留出的关系仅三种，不证明单一探针可跨模型移植、开放域核真或适合高风险场景。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口)已分开代理和外部验收，不采用后版结果。

### [Tabular Understanding](https://arxiv.org/html/2312.16702v1)

§§4–6/T6 将相同内容不同放置、文本推理和符号输出分开。若问题引用行序，重新排列会换真值，故完整 WikiTableQuestions 上关闭该类重排序；73.6% 是 GPT-3.5 的零样本 Norm + Mix 整套结果，不能归因表重排或当成同调用预算击败 Codex。多路径、预处理和验证都付费；作者也未排除 Wikipedia 数据见过的影响。Ch66 既有成对输入与评价合同，保持受限证据，不写书。

### [Experiential Co-Learning](https://arxiv.org/html/2312.17025v1)

§§3–4/T1 在固定良性软件任务上，将历史轨迹提炼为角色分别消费的经验，再与逐任务求解比较。Autonomy 是完整性、可执行性和嵌入一致性代理组合，不是实际人工接管；ChatDev→Co-Learning 的 Consistency `0.7909→0.7970`，运行 122.775s 仍慢于单 Agent 的 15.6s，非等质量、等预算性价比。经验建设与独立验收不免费，README 显示模块尚待集成。[Ch81](../../../../books/part-07-agent/81-workflow.md#passing-trace-可以归纳验收约束但不能冒充-workflow-定义)已分开轨迹、验收和授权；不写自动漏洞利用或执行不可信代码流程。

### [Reason about Reasoning](https://arxiv.org/html/2312.17080v1)

§§3–4/T2 把识别错解、定位首错和首错连原因都正确分成三个读数。GPT-4 在同一 1,573 份错解上对应 1,374/784/644；错解来自 MetaMath-7B 候选并人工标注，非全部题目和模型错误人口。T3 的 GSM8K 解题结果另报；prompt 示例数不齐，不作一般模型能力排名或证明某训练方法造成差距。Ch66 既有过程和结果验收分责，保分母即可。

### [SimulateBench](https://arxiv.org/html/2312.17115v1)

§§3–5/T1、T3–4 的 CA 将画像信息不足（Not-Know）与已知（Know）按 0.6/0.4 加权，再独立修改画像局部并更新 gold，比较变体间相对波动 RCoV。56 个画像、8,400 道题不是受试者；RCoV 用 CA 均值作分母，近零时不宜直接比较，低波动也不是高一致性。相关不解释机制因果，原仓 404 不能叫可复现。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)已有画像模拟不等人群或干预效应，留测量实例。

### [Grounding-Prompter](https://arxiv.org/html/2312.17117v1)

§§3–4.4/T2–3 先把画面和语音压成文字，再用全局与局部提示估开始和结束；纯文本 LLM 没直接读原视频。VidChapters-mini 的提示消融和拿掉某一模态的对照是不同干预，后者同时改示例和测试输入。监督 Moment-DETR 在一些 IoU 指标胜出，不能以作者的分布偏置推测删除反侧，也不能用小分母倍数当绝对增益。字幕、语音与多步推理成本仍在，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#派生模态与结构化载荷的事实责任)已有派生表示和原观察之别。

### [LLoVi](https://arxiv.org/html/2312.17235v1)

§§3–4.2/T1–3 将密集短 clip 字幕和长程纯文本问答分开。T1 固定 GPT-3.5、EgoSchema 500 题子集，Oracle 字幕较 LaViLa 高 14.0 个百分点；T2 改 LLM 不作同一对照。T3 同子集直答 51.8，先用字幕与问题做摘要为 57.6，但把备选答案也给摘要阶段反降至 55.9。缺关键动作字幕会限制后端；文本聚合不能重新观察画面，采样、captioner 和额外调用都计费。Ch23 已有证据载荷和消费者边界，不写书。

## 5. 缺口与下一步

- 13 个 New 经[系统首批四项](../_sources/daily-20231230/EVIDENCE_REVIEW_RUNTIME.md)和[论文九项](../_sources/daily-20231230/EVIDENCE_REVIEW_PAPERS.md)独核，两项接口沿独立发布回执。Spike No More 是唯一一处 Books，已[独立核实实际写后](../_sources/daily-20231230/BOOKS_POST.md)。
- **右界处置：** 11 项确版证据与 Books 已按[完整独立回执](../_sources/daily-20231230/EVIDENCE_REVIEW_RIGHT_EDGE.md)收口，[B 批八项](../_sources/daily-20231230/EVIDENCE_REVIEW_RIGHT_EDGE_B.md)为辅助交叉核。#275 TinyGPT-V 排除：早期确版 README、工件与结果图已包含主要机制、五轴测试及 GQA 反侧方向；v1 T2 给原始分数和特定训练配置，归一化旧图不能回算分数，但二者仍未给精度、设备与统一负载配平的部署证据。本窗不因 8GB 或 arXiv 日期重计。#531/#738 已消费[独立回执](../_sources/daily-20231230/REVISION_REVIEW_RIGHT_EDGE.md)，[分层抽检](../_sources/daily-20231230/EVIDENCE_REVIEW_RIGHT_EDGE.md#代表排除与来源边界)另核 7 个 New 样本、1 个具名 Cross 及 7 对 Replace，不推全栏穷举。
- **撤回隔离：** #738 只排除 [A-SDM v2](https://arxiv.org/abs/2312.15516v2)，不评分、不进 Books；v3 不回填。当次独立核已确认前日报的 v1 机制陈述和局部 profile 限制不依赖撤回版性能主张，不改前日报。
- **本窗终态保留项，不用于正面证据、不进入 Books，不支撑无遗漏或性能、安全保证：** OpenAI、Anthropic、Google、Meta 缺同期逐日目录或具名原件；Qwen、DeepSeek、智谱的具名版本切片不代旧 Research，Moonshot、MiniMax 等待可读同期技术原发；Seed 缺一条论文与可核中文／博客条目；Baidu 缺历史 Research。千帆的首日参数值、错误语义仅在取到同期接口定义或确切历史响应后重开相应声明；不影响「公开文档新增字段」的窄结论。各项只随具名原件重开，混元保持暂停。

## 6. 复核

复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（非本日报作者、非 Books 写入者）。

结论：通过

确认路径、标题及前一完整北京时间自然日。复用[两端实际榜和首批准入](../_sources/daily-20231230/CALIBRATION.md)，实际复取右缘标 12-29 的 754 榜位及 413/70/271 三栏；1,078 个 DOI 是发现界，不代实际公告日或其他分类全量。已按技术主题和状态复核全部 29 条材料：24 个 New、2 个工程事件、3 项不重复评分的修订。[系统四项](../_sources/daily-20231230/EVIDENCE_REVIEW_RUNTIME.md)、[论文九项](../_sources/daily-20231230/EVIDENCE_REVIEW_PAPERS.md)、[两项接口](../_sources/daily-20231230/RELEASE_REVIEW.md)、[右界 11 项与代表排除](../_sources/daily-20231230/EVIDENCE_REVIEW_RIGHT_EDGE.md)及[B 批](../_sources/daily-20231230/EVIDENCE_REVIEW_RIGHT_EDGE_B.md)均已对上实际稿，确认部署输出长度、仍需单独验收的质量代理和唯一整合不外推。

代表性排除核了 6 个普通 New、1 个防御边界、TinyGPT-V 的确版旧图差额、Cross #478 的同核心早稿以及 7 对其他 Replace；另复用已验两项修订、两条无实质改动及[定理勘误与官方撤回](../_sources/daily-20231230/REVISION_REVIEW_RIGHT_EDGE.md)。不把主题抽检写成全榜逐篇。逐项读来源终态及恢复点；定点重新取得两份空索引和 Seed 不完整返回，不据此宣告机构零命中。唯一 Ch28 修改另有[实际 Books 写后](../_sources/daily-20231230/BOOKS_POST.md)，低学习率反例限 v1 表 2。无未处理的可执行事项。

校验：`python3 scripts/validate_research.py --report papers/2023/12/30/README.md` 通过；报告和相关回执的本地链接及空白检查通过。
