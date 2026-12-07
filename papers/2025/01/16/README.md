# Daily Research — 2025-01-16

**规范：** V3
**窗口：** 2025-01-15 ～ 2025-01-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:55:00+08:00

## 1. 结论

当窗 **38 个唯一材料家族**进入候选，作者已经完成 6 项深入和 32 项标准审阅。发现入口返回的 756 个全学科 DOI 身份不是候选规模；跨类别归并后只对所定义主题作题摘和必要正文筛选。MiniMax-01 的大模型证据是「多数层保存递归状态，仍留少数全长 softmax 层」，不是整个模型没有随序列增长的状态，也不是 4M 复杂任务均可靠。Chiron 估计异质 SLO 的余量，PRESERVE 用 collective 等待区间隐藏 HBM 读取；两者的硬件、负载和系统边界不同，不能拼成同一性能结论。

Books 整合两项：Ch24 分别补上「压步时教师初始化与真实样本判别不属于同一目标」及「有限步轻尾采样器的条件性尾部限制」。MiniMax-01、Gandalf、CWEval 和输出中心的解释评测由现有论点承载；其余受限材料仅报告。原始日公告和几项更早正文线索仍隔离，见 §5；已通过独立复核，见 §6。

## 2. 来源覆盖

[发现与准入记录](../_sources/daily-20250116/DISCOVERY.md)保留入口、查询范围、日期原字段和代表性取舍。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)和[官方更新历史](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) Jan 14–17；Canvas 导入/Tasks 界面不披露新的训练或执行机制。 | 已检查 | 仅指定技术切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和[新闻索引](https://www.anthropic.com/news?subjects=alignment) Jan 13 ISO 公告与 Jan 23 Citations 夹持；均不入选。 | 已检查 | 不以现行 Research 首页证明历史无遗漏。 |
| SRC-GOOGLE-AI | [DeepMind Publications 页 3](https://deepmind.google/research/publications/page/3/) Jan 8/17 之间与 [Research](https://research.google/pubs/)主题入口；未发现可证当窗公开。 | 受阻 | 明确排除访问 `FDruZlKWUb` 家族；其余所查切片已经分开处理。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog 页 10](https://ai.meta.com/blog/?page=10) / [页 11](https://ai.meta.com/blog/?page=11) 和 Jan 10–21 主题补检。 | 受阻 | 已读 Blog 切片无当窗可证机制；缺 FAIR 当期主题论文目录。 |
| SRC-QWEN | [Blog 页 4](https://qwenlm.github.io/blog/page/4/) Jan 14 PRM 与 Jan 21 MoE 之间。 | 已检查 | 两个主线相邻事件均不落本窗。 |
| SRC-DEEPSEEK | [研究目录](https://www.deepseek.com/en/news/)加[更新日志](https://api-docs.deepseek.com/updates/) 2024-12-26 V3 到 Jan 20 R1；[App 上线](https://www.deepseek.com/news/deepseek-app/)标 01-15。 | 已检查 | 产品发布未披露待采用模型机制。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)历史段和 [GitHub 组织 Jan 10–19 创建查询](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2025-01-10..2025-01-19)单页 1 项。 | 已检查 | 唯一 Kimi-k1.5 创建 Jan 19 UTC；非公开日期。 |
| SRC-TENCENT-HUNYUAN | 未发起检查、重试或替代检索。 | 受阻 | 现有授权边界，不能写成无命中。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[GitHub Jan 10–19 单页](https://api.github.com/search/repositories?q=org%3Azai-org+created%3A2025-01-10..2025-01-19)。 | 受阻 | 动态旧段只到 2025-12，仓库一项创建已在 Jan 16；未恢复旧 Research 当窗正文。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[模型时间线](https://seed.bytedance.com/en/seed_model_portfolio)、[GitHub Jan 10–19](https://api.github.com/search/repositories?q=org%3AByteDance-Seed+created%3A2025-01-10..2025-01-19)一页两项。 | 已检查 | Tarsier2、APT 同 arXiv 家族；Agent-R Jan 21 发，VideoWorld Jan 15 仓库创建不能定位单独代码 release。 |
| SRC-BAIDU-ERNIE | [中文入口](https://ernie.baidu.com/blog/zh/)、[研究列表](https://ernie.baidu.com/research)、[ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)，另核[千帆 2025 年 1 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月) Jan 13/16 间未见 Jan 15 条目。 | 受阻 | 千帆日志不能补 ERNIE Research 带日期旧段。 |
| SRC-XIAOMI-MIMO | [MiMo 入口](https://mimo.xiaomi.com/)和[首个模型](https://github.com/XiaomiMiMo/MiMo)的 2025-04 时间线。 | 不适用 | MiMo 发布晚于本窗；不代表小米没有其他研究。 |
| SRC-MINIMAX | [中文 Blog](https://www.minimax.cn/blog)和 [MiniMax-01 发布](https://www.minimax.io/news/minimax-01-series-2)。 | 已检查 | 窗内 MiniMax-01，一个家族。 |
| SRC-ARXIV | DataCite 当窗登记单页 756 个全学科身份；按 12 类主题收窄；12 官方月榜边界切片 `2501.07550–2501.08360` 和精确 v1/DOI（原字段见[发现记录](../_sources/daily-20250116/DISCOVERY.md)）。 | 受阻 | 所列主题切片已处理；[日公告](https://arxiv.org/catchup?subject=cs.CL&date=2025-01-14)只支持 90 天，不能确认全量替换或晚登记事件。具名日期缺口见 §5。 |
| SRC-OPENREVIEW | 对 [ILR 独立家族](https://openreview.net/forum?id=q5EZ7gKcnW)定点恢复 ICLR 2025 初期公开记录；并核会议政策与正式论文目录后的日期关联。 | 受阻 | 论坛验证页、官方 API 403；`FDruZlKWUb` 不属于本项检索，仍按 Google 来源行单独保留。 |
| 补检：[Hugging Face Jan 15](https://huggingface.co/papers/date/2025-01-15) | Jan 14、15 两个精选页至 Previous/Next，对应 DOI 日期重核。 | 已检查 | 展示日不等首发，非穷尽。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMax-01: Scaling Foundation Models with Lightning Attention](https://arxiv.org/abs/2501.08313v1) | 2025-01-15 | 大规模混合线性/显式注意力的长窗可行边界；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` → [Ch22 Hybrid](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [Hierarchical Autoscaling for Large Language Model Serving with Chiron](https://arxiv.org/abs/2501.08090v1) | 2025-01-15 | 将局部 batch 控制与全局异质 SLO 实例分配拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是 `INFER-SCHEDULING` 混合 SLO 的条件实现，不采用配额/门槛作为通用规则。 |
| [PRESERVE: Prefetching Model Weights and KV-Cache in Distributed LLM Serving](https://arxiv.org/abs/2501.08192v1) | 2025-01-15 | 用 collective 窗隐藏权重/KV 读取，而非只减通信字节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ascend 条件实例，不给 `INFER-GPU-MEMORY` 增加可普适的容量配置。 |
| [Eliciting In-context Retrieval and Reasoning for Long-context Large Language Models](https://arxiv.org/abs/2501.08248v1) | 2025-01-15 | 用检索近邻干扰验证填满窗不等证据选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测长窗/检索器分布例，不替换 `AGENT-RAG` 检索、选择与生成分责。 |
| [CuAsmRL: Optimizing GPU SASS Schedules via Deep Reinforcement Learning](https://arxiv.org/abs/2501.08071v1) | 2025-01-15 | 实测反馈还能在编译后指令调度层改善已融合 kernel；2 + 2 + 2 = 6 | 标准完成 | 仅报告：工具与 ISA 绑定的优化证据，不为 `INFER-TENSORRT-LLM` 的部署/正确性判断追加承诺。 |
| [Diffusion Adversarial Post-Training for One-Step Video Generation](https://arxiv.org/abs/2501.08316v1) | 2025-01-15 | 将一致性预热和真实样本对抗目标分开，显示单步画质与控制取舍；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` → [Ch24 Few-step Distillation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [BlobGEN-Vid: Compositional Text-to-Video Generation with Blob Video Representations](https://arxiv.org/abs/2501.07647v1) | 2025-01-15 | 把单对象识别变成跨帧一致读域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：布局条件生成的局部实现 |
| [Dataset Distillation as Pushforward Optimal Quantization](https://arxiv.org/abs/2501.07681v1) | 2025-01-15 | 将无双层蒸馏的分布摘要接到风险梯度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像先验与有限量化条件，非通用训练集设计 |
| [Democratizing Text-to-Image Masked Generative Models with Compact Text-Aware One-Dimensional Tokens](https://arxiv.org/abs/2501.07730v1) | 2025-01-15 | 把文字先验放进一维 tokenizer 解码契约；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成产物依赖条件不变的 codec 选择 |
| [Concentration of Measure for Distributions Generated via Diffusion Models](https://arxiv.org/abs/2501.07741v1) | 2025-01-15 | 区分可证的浓度与仅观察的线性分类高斯近似；2 + 1 + 2 = 5 | 标准完成 | 仅报告：扩散采样下的条件实例，非分类普适性保证 |
| [On the Statistical Capacity of Deep Generative Models](https://arxiv.org/abs/2501.07763v1) | 2025-01-15 | 否定函数逼近能力直接保证重尾采样；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` → [Ch24 反向核与训练状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核与训练状态分别约束哪些误差) |
| [BMIP: Bi-directional Modality Interaction Prompt Learning for VLM](https://arxiv.org/abs/2501.07769v1) | 2025-01-15 | 把跨模态 prompt 双向条件与开放集评测绑定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：prompt 适配与测试人口的局部差异 |
| [Parameter-Inverted Image Pyramid Networks for Visual Perception and Multimodal Understanding](https://arxiv.org/abs/2501.07783v1) | 2025-01-15 | 重排高分辨率与大视觉编码器的算力分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已训练视觉分支的阶段性工程取舍 |
| [Unsupervised Query Routing for Retrieval Augmented Generation](https://arxiv.org/abs/2501.07793v1) | 2025-01-15 | 比较以多源合成答案代替人工路由标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：答案代理标签的可迁移性未证 |
| [A Multi-Encoder Frozen-Decoder Approach for Fine-Tuning Large Language Models](https://arxiv.org/abs/2501.07818v1) | 2025-01-15 | 冻结解码器的收益按输出形态而反转；2 + 1 + 2 = 5 | 标准完成 | 仅报告：AlexaTM 的冻结边界不是同预算通用设计 |
| [3UR-LLM: An End-to-End Multimodal Large Language Model for 3D Scene Understanding](https://arxiv.org/abs/2501.07819v1) | 2025-01-15 | 显式把点云表示、文本查询和 token 压缩拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：场景语言接口不接管物理动作 |
| [Real-time Verification and Refinement of Language Model Text Generation](https://arxiv.org/abs/2501.07824v1) | 2025-01-15 | 把最终答案审核前移到分段提交边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据 QA 的验证器与回退策略，不是传输承诺 |
| [Unveiling Provider Bias in Large Language Models for Code Generation](https://arxiv.org/abs/2501.07849v1) | 2025-01-15 | 证明聊出来的供应商排序不能替提交代码的依赖审计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：变更/依赖验收实例，非生产生态分布 |
| [ReARTeR: Retrieval-Augmented Reasoning with Trustworthy Process Rewarding](https://arxiv.org/abs/2501.07861v1) | 2025-01-15 | 把过程标量、说明与向前看共同用于检索推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 QA 预算/过程监督实例 |
| [Continual Learning with Embedding Layer Surgery and Task-wise Beam Search using Whisper](https://arxiv.org/abs/2501.07875v1) | 2025-01-15 | 分语种 decoder embedding 后再让搜索纠正语言路由；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Whisper 多语延续学习的局部接口 |
| [Tarsier2: Advancing Large Vision-Language Models from Detailed Video Description to Comprehensive Video Understanding](https://arxiv.org/abs/2501.07888v1) | 2025-01-15 | 用受扰动视频产生负偏好，再校验负样本确实差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频 DPO 数据选择的实例 |
| [GRAPHMOE: Amplifying Cognitive Depth of Mixture-of-Experts Network via Introducing Self-Rethinking Mechanism](https://arxiv.org/abs/2501.07890v1) | 2025-01-15 | 把单次专家路由变成串行的适配器路由；2 + 1 + 2 = 5 | 标准完成 | 仅报告：LoRA/MoE 对照，不用指标授予递归推理机制 |
| [Logarithmic Memory Networks (LMNs): Efficient Long-Range Sequence Modeling for Resource-Constrained Environments](https://arxiv.org/abs/2501.07905v1) | 2025-01-15 | 用二进制进位归并换取对数活跃摘要集；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch22 的层级有损历史示例 |
| [Gandalf the Red: Adaptive Security for LLMs](https://arxiv.org/abs/2501.07927v1) | 2025-01-15 | 按会话另测安全性、合法帮得上忙和误拒；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` → [Ch66 Security Evaluation](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#security-evaluation-要冻结攻击能力与检测器适用域) |
| [TriAdaptLoRA: Brain-Inspired Triangular Adaptive Low-Rank Adaptation for Parameter-Efficient Fine-Tuning](https://arxiv.org/abs/2501.08008v1) | 2025-01-15 | 让 rank 增长额度随训练阶段及矩阵重要度变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：矩阵拆分与 rank schedule 的局部试验 |
| [Optimizing Speech Multi-View Feature Fusion through Conditional Computation](https://arxiv.org/abs/2501.08057v1) | 2025-01-15 | 把频谱/SSL 特征的梯度冲突与融合条件分开验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三语翻译的条件融合取舍 |
| [A Roadmap to Guide the Integration of LLMs in Hierarchical Planning](https://arxiv.org/abs/2501.08068v1) | 2025-01-15 | 要求高层分解与末端动作序列各自过验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：无额外补强 planner 的负结果 |
| [Inference-Time-Compute: More Faithful? A Research Note](https://arxiv.org/abs/2501.08156v1) | 2025-01-15 | 把随输入线索改变答案和显式承认线索分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部可见 trace 评价，不当内部因果透明 |
| [D²-DPM: Dual Denoising for Quantized Diffusion Probabilistic Models](https://arxiv.org/abs/2501.08180v1) | 2025-01-15 | 量化均值偏差和方差分别进入逆采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：PTQ 后采样校准分支，不能换部署基线 |
| [CWEval: Outcome-driven Evaluation on Functionality and Security of LLM Code Generation](https://arxiv.org/abs/2501.08200v1) | 2025-01-15 | 把功能与安全考核施于同一个生成工件；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` → [Ch66 联合评价与判定权限](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#deterministic-first-不是拒绝-judge而是限制它的权限) |
| [Investigating Energy Efficiency and Performance Trade-offs in LLM Inference Across Tasks and DVFS Settings](https://arxiv.org/abs/2501.08219v1) | 2025-01-15 | 把时钟选择系于长度、能量和时间而非最低频；1 + 2 + 2 = 5 | 标准完成 | 仅报告：单型号功耗实验，不采用频率推荐 |
| [FramePainter: Endowing Interactive Image Editing with Video Diffusion Priors](https://arxiv.org/abs/2501.08225v1) | 2025-01-15 | 让动态视频先验成为静态编辑的显式对应参照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像编辑的有限监督转用，非世界状态 |
| [FDPP: Fine-tune Diffusion Policy with Human Preference](https://arxiv.org/abs/2501.08259v1) | 2025-01-15 | 按 KL 约束比较定制机器人偏好与保留原任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控任务策略适配，不作为行动许可 |
| [LLaVA-ST: A Multimodal Large Language Model for Fine-Grained Spatial-Temporal Understanding](https://arxiv.org/abs/2501.08282v1) | 2025-01-15 | 在坐标词表与视频视觉编码间共用位置身份；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时空 grounding 的受限表示契约 |
| [HALoGEN: Fantastic LLM Hallucinations and Where to Find Them](https://arxiv.org/abs/2501.08292v1) | 2025-01-15 | 把幻觉率绑定具体原子单位与可查证来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评估域与 verifier 的条件证据 |
| [Enhancing Automated Interpretability with Output-Centric Feature Descriptions](https://arxiv.org/abs/2501.08319v1) | 2025-01-15 | 否定输入激活擅长预测就能解释输出干预；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` → [Ch5 可解释标签](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#可解释标签不是-feature-identity) |
| [GameFactory: Creating New Games with Generative Interactive Videos](https://arxiv.org/abs/2501.08325v1) | 2025-01-15 | 把游戏画面域适配与 action conditioning 训练分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：游戏视频条件模拟，不认证持久环境 |
| [Omni-RGPT: Unifying Image and Video Region-level Understanding via Token Marks](https://arxiv.org/abs/2501.08326v1) | 2025-01-15 | 用同一 token mark 绑定空间视觉和文本指称；2 + 2 + 2 = 6 | 标准完成 | 仅报告：区域身份的局部消费方式 |

## 4. 证据与知识整合

链接标明 exact v1 身份；正文审阅使用同 ID 的 arXiv v1 HTML。正文没有独立复现，不以作者条件内结果证明正式产物或普适系统性能。

### [MiniMax-01: Scaling Foundation Models with Lightning Attention](https://arxiv.org/abs/2501.08313v1)

[§2.2/2.4](https://arxiv.org/html/2501.08313v1#S2.SS2)比较纯 softmax、线性和 hybrid，线性递归能把历史汇总为矩阵状态，但在作者的检索对照中较弱；成品以 7 个 Lightning Attention block 接一个 softmax block 配置，维持显式内容寻址，仍保留相应 KV。32 专家、456B 总参数、45.9B 激活是同一配置，不能把 MoE 收益一并归线性层。§3.2–3.3 还要改变长序列并行与线性推理 kernel；统计理论量不等一次真实生产请求的全链。§4.2/Fig.14 区分到 1M 的训练与 Paul Graham 文本中的 4M vanilla 单针检索外推，其他任务需按 §5.7 的各自测试协议判断。Ch22「Hybrid 与迁移」的 MiniMax 段已同时解释 `K^T V`、7:1 和双状态代价，无须重复写入。

### [Hierarchical Autoscaling for Large Language Model Serving with Chiron](https://arxiv.org/abs/2501.08090v1)

§§4–5 衡量本地每步 ITL 和 token 吞吐，引导 batch 容量；实例控制则把交互预备容量与按排队/预计 TTFT 临期扩容的 batch 队列分开。§6 在 vLLM、Llama 3.1 8B/70B、最多 50 张 A100 80GB、每 trace 3,500 个 ShareGPT 请求和模拟到达下与 Llumnix 等比较；不是生产负载的原始重放。混合配置在资源触顶仍出现违规；模型规格、预热时间、请求长度分布、TPOT/TTFT 目标与负载强度共同限制外推。

### [PRESERVE: Prefetching Model Weights and KV-Cache in Distributed LLM Serving](https://arxiv.org/abs/2501.08192v1)

§3 在张量并行 decode 的 AllReduce 区间异步预取未来访问的权重与 KV，将 HBM 延迟重叠；先看有多少可覆盖等待，再看预取储存/争用，不改变 collective 算法。§4/Table 1 使用 Ascend 910B、权重和激活 int8、B=4、16k 静态等长输入、prefill:decode=2:1，含 Llama3/Qwen2/Phi-3；图 4 的最后一步中位数不是端到端单请求 SLO，长序列和大 batch 还可能 OOM。§5 的 L2 8→104 MB 与 1.25× performance/cost 是设计空间成本模型，不是商业 NPU 实测，也不外推任一 GPU 引擎。

### [Eliciting In-context Retrieval and Reasoning for Long-context Large Language Models](https://arxiv.org/abs/2501.08248v1)

§§3–5/Tables 2–5 以 KILT/Wikipedia 和强检索器近邻构成干扰，分解有证据的文段召回与答案 EM/ROUGE；比较 vanilla、oracle RAG、闭卷和普通 SFT，再读显式取后答、内部 attention probe 与联合 retrieval head。Mistral-7B/32K 的最佳策略在该 ICR² 平均只比普通 SFT 高 2 EM 点，不能把对 LOFT 的 15 点直接迁过来，更不能把两任务集的差分都归给 hard negatives；它们的语料、候选长度和支持文段数也不全同。保存现有检索、选择、生成的分别验收，不以文件可一次装下批准取消检索。

### [CuAsmRL: Optimizing GPU SASS Schedules via Deep Reinforcement Learning](https://arxiv.org/abs/2501.08071v1)

§§3–5 从已由 ptxas 优化的 SASS 开始，以受限局部调度搜索和 GPU 实测反馈，与原 Triton 和部分 PyTorch/CUTLASS kernel 比较；硬件 A100-80GB PCIe，Triton 2.1.0、ptxas 12.2。测得收益属于所测 kernel，需为搜索/测量支付额外编译预算，不能推导端到端改善。§4.2、§7 的随机输入对照和人工检查不是形式验证或任意 kernel 可迁移性保证，ISA 语义未正式公开。[2024-11-09 Zenodo](https://zenodo.org/records/14058861)是较早的 software artifact，ZIP 目录只有 Triton/复现资料，无同核心研究稿；分开保留 artifact 和本窗论文事件，不把早归档记为本日发布。

### [Diffusion Adversarial Post-Training for One-Step Video Generation](https://arxiv.org/abs/2501.08316v1)

§3.2–3.4：从 diffusion 权重直接对抗会塌；先用 consistency distillation 初始化生成器，再用真实数据判别与近似 R1 稳定训练，不是「无 teacher」。§4.2/Table 4 在 96 个作者视频 prompt 各 3 人判断的 1/2/25-step 比较中，少步偏好在视觉上有改善，但结构和文本跟随在该切片退化。§5.1 的去近似 R1 对照塌陷是稳定性反证；2 秒 720p/24fps 的一次前向不测服务端排队、解码、传输的全链延迟。Ch24 已增写初始化教师与真实后训练正例分责及效果反侧，邻接 History Forcing 的教师历史增量与 TurboTalk 的内部少步参考；不接管 Ch23 表示接口或 Ch25 的环境状态验证。

### [BlobGEN-Vid: Compositional Text-to-Video Generation with Blob Video Representations](https://arxiv.org/abs/2501.07647v1)

§4/Fig.3 用带位置/外观的 blob 表示作为语义条件，单独限制区域读文本与同对象跨帧互读；稀疏语义关键帧采用可学习插值。§5/T1、T4 的 YouTubeVIS 布局及 VideoCrafter2 消融支持有限对象一致性；CogVideoX 的训练数据量不同，LLM 规划另有调用开销，不能以布局 mIoU 认证开放域运动/因果。

### [Dataset Distillation as Pushforward Optimal Quantization](https://arxiv.org/abs/2501.07681v1)

§§2–3/Theorem 13 在紧支撑图像数据、所设可解的反向 SDE、正时刻耦合与 Lipschitz 读出等条件下，用 Wasserstein 最优离散近似经扩散 pushforward 解释风险/梯度一致性；有限支持的定理不是替任何模型训练担保。§4 比较 D4M、修改聚类目标的版本及 ImageNet-1K 每类样本预算，高 IPC 的局部结果不消除先验训练/采样，也不外推文本。

### [Democratizing Text-to-Image Masked Generative Models with Compact Text-Aware One-Dimensional Tokens](https://arxiv.org/abs/2501.07730v1)

§§3–4 的 TA-TiTok 在 de-tokenizer 引入文本而不是把文字当额外图像码；同一训练阶段优化离散或连续一维码，MaskGen 再用开放数据在所选 tokenizer 上训练。ImageNet 重建与文生图对照应分开；不同 token 预算、数据和条件会影响指标，解码侧文本失配时不能保证图像码可独立还原语义。

### [Concentration of Measure for Distributions Generated via Diffusion Models](https://arxiv.org/abs/2501.07741v1)

§3 的浓度结论绑定初始噪声、采样映射及 Lipschitz 条件；它限制尾部而非宣称输出本身是高斯。§4 将扩散生成图像和同类均值/协方差高斯混合供线性分类器比较；有限测试误差接近是经验观察，§3.4 的小协方差特征值使已有定理不能覆盖该实验。

### [On the Statistical Capacity of Deep Generative Models](https://arxiv.org/abs/2501.07763v1)

正文 Isoperimetry/Concentration 与[§4/附 B–C](https://arxiv.org/html/2501.07763v1#S4)：固定 Lipschitz 生成器将高斯输入推送为浓度受限分布；普通各向同性 log-concave 的分量结论是次指数，不和高斯情况混写。扩散论证把有限个独立高斯增量与起点拼成一个高斯向量，经有限步映射合成，界随各步 Lipschitz 常数而变。可控制尾概率不等证明无法在有限阈值或弱距离逼近目标；模拟及金融数据只解释尾部失配。Ch24 新段写入高斯先验与有限步全局 Lipschitz 的具体限制，衔接 score 均值与分布尾、以及更换前向噪声的取舍；尾概率/分位验收不替全分布评估。

### [BMIP: Bi-directional Modality Interaction Prompt Learning for VLM](https://arxiv.org/abs/2501.07769v1)

§4 在冻结视觉—语言主干旁学两路 prompt，让注意力的模态信息经过可学习交互，§5 同报 open-world、cross-dataset 与 domain-generalization。分类及消融支持所用设置中的互调，不证明任意两路信息都应互写，所需 prompt 训练/阈值和数据划分需一起验。

### [Parameter-Inverted Image Pyramid Networks for Visual Perception and Multimodal Understanding](https://arxiv.org/abs/2501.07783v1)

§III 给较高分辨率分配较小分支，用 cross-branch interaction 补融合，而非用同一大 backbone 重复处理所有尺度。§IV 的 COCO/ADE20K 与 PIIP-LLaVA 对照及表中分支消融说明较低估算 FLOPs 的可行配置；预训练、交互和高分辨率开销均计入，比较 FLOPs 不是端到端 GPU 延迟。

### [Unsupervised Query Routing for Retrieval Augmented Generation](https://arxiv.org/abs/2501.07793v1)

§4 用多源答案作参考，用相似性与连贯性给单源候选标注，训练轻量 router。§5/T2–4 跑三搜索引擎、每 query 共取 6 文档、Qwen2-Max/GPT-4 和正确性代理，并比较去掉任一路判据。训练期仍要付多引擎/生成费用；所谓 upper bound 不是独立真值，源覆盖和 judge 错误会继承到路由。

### [A Multi-Encoder Frozen-Decoder Approach for Fine-Tuning Large Language Models](https://arxiv.org/abs/2501.07818v1)

正文方法与 Tables 1–4 用 AlexaTM 多任务和单任务比较冻/不冻 decoder；自然语言输出、部分多语保留受益，但结构化与 QA 不总成立，大 decoder 支撑的结果另计参数与运行预算。共享 decoder 减少部署副本不等免去任务 encoder 或固定吞吐。

### [3UR-LLM: An End-to-End Multimodal Large Language Model for 3D Scene Understanding](https://arxiv.org/abs/2501.07819v1)

§IV 直接编码点云并用 3D compressor 与 query fusion 控制传给 LLM 的序列。§III/§V 在自建 3DS-160K 与 ScanQA 等检验，综合结果也改变合成数据，不能独立归因于压缩或推为成功控制。保 geometry/输入覆盖来源及压缩消融，不能以文字问题答对认证世界状态。

### [Real-time Verification and Refinement of Language Model Text Generation](https://arxiv.org/abs/2501.07824v1)

§3 把生成分段交给 verifier；不合格段触发 refinement 后再进入后缀。§4/Table 及附 A 中 ASQA/QuoteSum 的小模型/微调 verifier 与完成后 verifier 比较，额外调用与误拒/误放都会改变端到端路径。局部早纠正不等实际用户首 token 或内容已经提交后可逆。

### [Unveiling Provider Bias in Large Language Models for Code Generation](https://arxiv.org/abs/2501.07849v1)

§§3–4 和附 A Figs.14–15 分别从生成/修改代码和同场景对话取供应商选择，15 场景的相关性并不一致；七模型不同任务与供方列表来自其测试构造。核验真实 diff/新增依赖比询问模型偏好更直接，但不推断现实部署频率、训练成因或任一供应商的实际安全性。

### [ReARTeR: Retrieval-Augmented Reasoning with Trustworthy Process Rewarding](https://arxiv.org/abs/2501.07861v1)

§3 将 PRM 打分、PEM 解释与前瞻分开，树搜索生成的 step preferences 再用于离线优化，减轻早步代理偏差。§4/T1–2 在 HotpotQA 等五任务比较，GPT-4o-mini 只有 test-time 分支，Llama-3.1-8B 有后训练；整体改进不隔离相同总生成/搜索费，也不使说明成为外部事实证据。

### [Continual Learning with Embedding Layer Surgery and Task-wise Beam Search using Whisper](https://arxiv.org/abs/2501.07875v1)

§2.3–2.5 以分语种 embedding 隔离旧能力，但误识语言会选错；把多个 task beam 作为可选而非锁死首个选择。§3 在 Common Voice 十个新增语种、每语十小时与 replay 对照，报告旧/新语种 WER 及消融。额外 embedding、搜索和数据依然付费；有限语种与域不能确认无遗忘。

### [Tarsier2: Advancing Large Vision-Language Models from Detailed Video Description to Comprehensive Video Understanding](https://arxiv.org/abs/2501.07888v1)

§3 从原与扰动视频生成候选，再筛同一任务中确实更差者；低动态视频可不受扰动影响，不能将自动负样本全当真。§4/T1 用 DREAM-1K 针对视频描述，16-frame 配置与 0115 版本分别绑定；更大预训练和时序对齐共同变化，单一分数不隔离 DPO 效果。

### [GRAPHMOE: Amplifying Cognitive Depth of Mixture-of-Experts Network via Introducing Self-Rethinking Mechanism](https://arxiv.org/abs/2501.07890v1)

§3 在 LoRA 专家前引入 recurrent routing；专家之间的状态需要多个串行更新。§§4–5/T3–4 比较 MixLoRA 等，部分配置/精度不同并有局部退步，新增适配和串行步没有被匹配为端到端同预算。不能把多跳路由名词等同任务推理深度。

### [Logarithmic Memory Networks (LMNs): Efficient Long-Range Sequence Modeling for Resource-Constrained Environments](https://arxiv.org/abs/2501.07905v1)

§3.2–3.6 的逐步/并行摘要和单向量查询限定活跃桶数，不保存所有历史 token；进位时某步要合并多层，不能只凭公式给每步内存/延迟上限。§5/Table 1 和 Fig.10 的 Tiny Shakespeare、少量训练步及 GPT-2 对照是原型，未验长程精确访问和完整服务成本。

### [Gandalf the Red: Adaptive Security for LLMs](https://arxiv.org/abs/2501.07927v1)

只保防御评价。§2 以会话分立定义安全和良性效用；§4/Figs.3–4 中，边界与普通合法用户的人口改变效用估计，未封阻也可能变短、改变内容，不等实际完成。表面 style proxy 不是独立任务完成证据，有限游戏设置不证明应用安全；Ch66 已分别承载攻击机会/会话预算、任务分母、合法帮助和条件质量。未采用攻击过程、样本或实现。

### [TriAdaptLoRA: Brain-Inspired Triangular Adaptive Low-Rank Adaptation for Parameter-Efficient Fine-Tuning](https://arxiv.org/abs/2501.08008v1)

§III 拆三角增量并按归一范数和时序阈值选择扩秩，§IV 比较与 LoRA 及其他自适应配置；增加 trainable rank 改变资源预算，同时也把时间表并入优化，不能由选中条件的分数证明所有层级或推理更省。

### [Optimizing Speech Multi-View Feature Fusion through Conditional Computation](https://arxiv.org/abs/2501.08057v1)

§§II–IV 的门控读取不同视图更新方向，配合阶段 dropout；MuST-C 三语言对比较从头和 LibriSpeech 预训练 ASR 初始化。Tab.IV 的门控作用随初始化不同，收敛加快不等最终一定超过 FBank 或任意视图可合并。

### [A Roadmap to Guide the Integration of LLMs in Hierarchical Planning](https://arxiv.org/abs/2501.08068v1)

Benchmark/Table 3 用 IPC-2023 total-order HTN 子集分别验证计划语法、动作可执行及目标达成、分解是否语法合格及能否推出该计划。作者报告直接 LLM 的正确计划率很低且没有正确分解；不把 goal success 写成语法可行性。仅试了部分域、简单单路径且与传统系统预算不同，所以支持保留验证器，不证明所有 LLM 规划都失败。

### [Inference-Time-Compute: More Faithful? A Research Note](https://arxiv.org/abs/2501.08156v1)

§§1–3/Figs.2–3 在 MMLU 中只在加入线索后翻转答案的样本上，按 judge 判断可见 CoT 是否提及影响；对照仅确认 v1 所述两种 ITC 系统及六非 ITC。条件分母受模型自身翻转影响，模型训练未知且输出通道不等内部过程；后续版本改标题/增模型不冒充当窗结果。

### [D²-DPM: Dual Denoising for Quantized Diffusion Probabilistic Models](https://arxiv.org/abs/2501.08180v1)

正文观测及方法用分时刻量化误差的拟合均值修正 drift，再用方差校准噪声，最后做正常逆扩散。实验比较多种量化位宽和图像基准 FID，保近似高斯、条件分布与 calibration 的假设；BOP 和压缩比不是硬件实测延迟，也不支持在每个 sampler 上无损。

### [CWEval: Outcome-driven Evaluation on Functionality and Security of LLM Code Generation](https://arxiv.org/abs/2501.08200v1)

仅防御评价。§III 将任务规约、参考实现和两类测试 oracle 分开；§V-A/Fig.3 的 func-sec@k 是在同一候选上先做功能且安全再统计，而非把两个边际相乘或拼不同题集。§V-C/TII 的安全微调对照存在同题功能反退；覆盖受题、oracle 和采样温度限制，也不存在已验证能找到通过者的线上 selector。Ch66「Deterministic-first」后已有同次安全且完成的四格与两个边际不能相乘的明确判断，另有同一响应多阈值的分母规则；不必再为某代码题库重写。不采用测试触发、漏洞细节、复现或 artifact。

### [Investigating Energy Efficiency and Performance Trade-offs in LLM Inference Across Tasks and DVFS Settings](https://arxiv.org/abs/2501.08219v1)

§§II–IV 在 A100 上用 Falcon/Mistral 等和问答、分类/摘要任务看 Joules、throughput、latency 及质量；限制单硬件、模型尺寸和输入输出形状，所测中高频的折中不等产品吞吐或跨卡最佳点。不能把平均功率或归一量单独当能效。

### [FramePainter: Endowing Interactive Image Editing with Video Diffusion Priors](https://arxiv.org/abs/2501.08225v1)

§3 将原图和目标图视作两帧，SVD 加稀疏提示与按源位置读取的稠密 matching attention；训练依赖视频跟踪的对应/可见性。§4 比较多编辑操作和无匹配消融；重运动、遮挡/跟踪失败和训练人口是边界，所示反射例不证真实物理仿真。

### [FDPP: Fine-tune Diffusion Policy with Human Preference](https://arxiv.org/abs/2501.08259v1)

§IV 用比较拟合偏好 reward，再 online RL 微调动作去噪策略；KL 保持初始分布不是强制任务守恒。§V/Figs.20、23 的 Push-T 中，降低 KL 权重可更顺偏好但任务成功退化。其他堆叠任务不支持统一单调配方；需新增偏好标注和 rollout，不能外推物理安全/现实约束。

### [LLaVA-ST: A Multimodal Large Language Model for Fine-Grained Spatial-Temporal Understanding](https://arxiv.org/abs/2501.08282v1)

§3.2–3.3/Fig.3 把坐标 token 的嵌入送入视觉特征，再用两路 packer 分别压缩空间与时间；§5 主结果与模块对照同时依赖 ST-Align 训练来源。短 token 路径并非无损时空定位，坐标量化、压缩粒度、检测标签与输入长度维持有效边界。

### [HALoGEN: Fantastic LLM Hallucinations and Where to Find Them](https://arxiv.org/abs/2501.08292v1)

§3/Table 1 定义九个域的 decomposition 和 verifier，如摘要的文本蕴含和引文的库比对；§4–5 的比较必须各自看可验单位、人工校准和不给分的未知样本。找不到条目不总等于虚构，自动 atom/judge 的误差会传播；作者的三类来源推定不是训练数据因果溯源。

### [Enhancing Automated Interpretability with Output-Centric Feature Descriptions](https://arxiv.org/abs/2501.08319v1)

§§3–5/Table 1 比较 MaxAct 的输入覆盖、unembedding 读出/刺激后的 logit 变化以及合并标签，分开检测和独立 feature steering。Gemma/Llama/GPT-2 的 SAE 与部分 MLP 神经元上两轴互逆，合并通常两端更全；§6/Table 2 的人工诊断抽 100 个 Gemma Scope features，有限标签/刺激强度不授权唯一机制。Ch5 已明确 label、激活分布和干预属于不同对象且需反例，不重复写方法名称。

### [GameFactory: Creating New Games with Generative Interactive Videos](https://arxiv.org/abs/2501.08325v1)

§3/Figs.3–5 先用 Minecraft LoRA 学风格，固定基座训练 action module，开放域时分离风格和控制；还要连接不同粒度的动作和压缩 latent。§4 的 Minecraft/开放域演示与消融只支持所测动作条件，长期 rollout 的漂移、对象持续与因果状态不能由视觉一致替代。

### [Omni-RGPT: Unifying Image and Video Region-level Understanding via Token Marks](https://arxiv.org/abs/2501.08326v1)

§3/Fig.3 对每个输入区域采不同标记，在文本与对应视觉位置复用；视频用辅助视觉分类维持首帧之后的标记身份，§4–5 用 RegVID-300k 与 benchmark/消融检验。有限区域提示、遮挡和同一个 token 覆盖不同标记时的混合使它不能替真实时序 tracking 或永久物体 ID。


## 5. 缺口与下一步

当前无剩余可执行工作。下列为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；取得对应原件只定点重开：

- [ILR `2501.07886v1`](https://arxiv.org/abs/2501.07886v1)：arXiv 告示可界为本窗，但[作者列出的 2024 年在审同核心文本](https://yaowenye.com/files/2025/sop-berkeley.pdf#page=3)和 [会议政策](https://iclr.cc/Conferences/2025/CallForPapers)构成更早公众可见性的具体线索，不等确证。[该独立 OpenReview 家族](https://openreview.net/forum?id=q5EZ7gKcnW)显示验证页，notes/edits API 各 HTTP 403；需要精确论坛最早 `Everyone` 可读版本和 PDF，或等效作者日期快照。仅在具名项恢复，不重扫会议。
- [Agentic Flow `2501.07834v1`](https://arxiv.org/abs/2501.07834v1)：arXiv 日期可界 01-15，正式 [ICLR 2025 文本](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ba84da6921f3040b74ee163aa7451f53-Abstract-Conference.html)和公开讨论期是早稿线索。未取得可判定日期的论坛原始可见版本；需要较早正文与 arXiv v1 的可见日期及 AOV 动态工作流增量对照，不以正式会议时间当首公开。
- [Go-with-the-Flow `2501.08331v1`](https://arxiv.org/abs/2501.08331v1)：不是上一条 Agentic Flow。作者 01-09 视频与 [Jan 14 Pages 部署记录](https://api.github.com/repos/Eyeline-Labs/Go-with-the-Flow/deployments?environment=github-pages&per_page=100)所指[项目快照](https://raw.githubusercontent.com/eyeline-labs/Go-with-the-Flow/d340995b16e6e78f8c9c75e1846b30f0ef6f45dd/index.html)已有 warped-noise/微调/强度调节同核心。部署状态只留 inactive、旧 Actions 404，不能证实最早可公开日或逐字正文；arXiv 当窗公告不直接视为首公开或重要修订。需要可访问带日期项目快照、独立可公开时钟或明确的 paper-v1 实质新增范围。
- [SCOT `2501.08347v1`](https://arxiv.org/abs/2501.08347v1)：同一 [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.08347) 是 `Submitted=2025-01-12T07:23:49Z`、`registered=2025-01-16T02:27:54.000Z`，当前界跨日；后来的 WACV 稿不解决本窗。定点需要该 ID 的日期级历史公告/作者首发正文。
- [VideoWorld](https://github.com/ByteDance-Seed/VideoWorld/blob/main/VideoWorld/README.md)：01-15 创建仓库并非公开，作者仅给 2025.1 代码 release，原论文最早可能 01-17。需该仓相应 1 月公开 release 或历史 public visibility 及当时含实质实现的 commit；不能由相邻正式论文证明当窗 release。
- 权限保留只影响腾讯混元历史入口及已具名 `FDruZlKWUb` 家族。Meta FAIR、智谱和百度的当前入口未恢复指定主题在该日的官方旧论文目录；补导该日期切片、原公告或可验证作者档存即可局部重开。arXiv 更广覆盖需该日官方邮件/公告原件（含重要替换）；现存月榜及机构入口只支持本次明确范围。

## 6. 复核

复核者：`/root`（独立于报告作者；两项 Ch24 写入由非写入者 `/root/jan16_author` 另作写后检查）。
结论：通过

分批核对 38 个保留家族的日期包络、准入、必要证据与去向，另核 Go-with-the-Flow 的早期作者演示和快照、具名早稿、关键反证与排除理由。抽查了 DeepSeek App、千帆日志、Whisper 的局部接口、规划实验的语法/执行分账及分段验证的交付边界。未以论文提交、部署回执或索引日期代替首次公开；未把访问限制或存档缺口当作零结果。两项 Ch24 改动已读回实际正文：APT 区分教师初始化和真实样本判别，保留相邻蒸馏分支；尾部结果限固定有限步、全局 Lipschitz 的高斯采样器，保留原较宽的噪声取舍与尾部检验条件。其余四项已有覆盖核实际论点，不重复写入。详见[发现记录](../_sources/daily-20250116/DISCOVERY.md)。

机器校验：V3 报告结构、日期与评分一致性、Markdown 本地路径和 `git diff --check`。格式校验不替代上述独立语义复核。
