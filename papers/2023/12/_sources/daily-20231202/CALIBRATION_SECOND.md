# 2023-12-02 Daily：第二批 New/Cross 独立校准

复核者：主对话，非本日报作者。直接取北京时间 12-01 的[右缘原榜](https://web.archive.org/web/20231201152911id_/https://arxiv.org/list/cs/new)，1,394,787 bytes、696 行；核 [作者定点回执](ARXIV_SUPPLEMENT.md) 的完整摘要与代表排除，按候选新增命题推进，不替精确版本证据和日级验收。

| 原榜 | 独立处置与必要限制 |
| --- | --- |
| N7 CompFuser、N16 DreamSync、N19 Web Retrieval、N21 C3Net | 可推进，分别核有布局约束的逐对象编辑、双评价器选中自产图再训练、检索结果实际更新预测器、共享控制分支的多条件对齐。不能把四组定性观察合并成可验证的通用生成或质量收益，逐一保持训练/评估同源、候选生成和计算费用。 |
| N59 Sampling Watermark、N66 GELDA、N158 TrustMark | 限来源授权和可靠性评价。N59/N158 只读检测/误报和内容质量的聚合对照，不处理去除、规避或复现。N66 独立核模型提出待标属性与核验标签两环、人工不可省边界，不替有害属性的人群决策。 |
| N80 Adaptive Early Exiting、N91 FedMPQ、N95 RDMA Sparse Matmul、N111 Packrat | 可推进：无线信道与本地模型信心共同决定卸载、设备与层双维分配且聚合不保持本地低精度、异步稀疏算子与不同分布的通信不平衡、以及有限 CPU 的副本/线程/子批优化。四者分别约束旧方案，不把传统分类、FL 与稀疏图乘当 LLM 生产回归。N111 的机构月份日期先保为线索，只有带日的更早正文才改事件。 |
| N118 ICL Invariance、N133 LMRL Gym | 可继续；前者的线性回归明确存在无序演示的对称性要求，不外推序列任务；后者必须分环境反馈、轨迹和离线 benchmark，不用只有模拟对手的一项成绩代表任务泛化。LMRL [作者 PDF](https://lmrl-gym.github.io/static/paper.pdf#page=1) 首页月级标签不自动早于日榜，需要确切早日正文才重判。 |
| N278 CDS、N326 RPQ、N335 AlignBench | 可继续：CDS 只核用已有中间特征约束来源几何且区分编辑，RPQ 核固定 Recall@10 和不同图/内存/重排下的真实吞吐，AlignBench 只核原件新增 benchmark 的维度/参照/人评，避免重复 CritiqueLLM 模型机制；作者仓空切片不是早稿全否。 |
| N343 STAMINA、N347 Spacewalk-18、N348 CoDi-2 | 可继续。稀疏适配持续吸收序列概念须核零额外推理参数是否转移了训练/保留成本；Spacewalk 要单报限定场景窗口和模态保证，不能说航天应用证明跨所有视频；CoDi-2 的重点是 interleaved LLM 产连续特征的接口，与原 CoDi 只泛称 `any-to-any` 不同。具名 [CoDi 前作](https://www.microsoft.com/en-us/research/blog/breaking-cross-modal-boundaries-in-multimodal-ai-introducing-codi-composable-diffusion-for-any-to-any-generation/) 确是不同核心，现见站外 [CoDi-2 列表](https://mm-llms.github.io/posts/CoDi-2/) 不足以证明同核心正文更早公开。 |
| N364 Latent Preference Biases、N366 IMMA | 只准防御性测量或供应链治理。层中可读属性不是输出、观点或取消拒答的手段。IMMA 的受测正常质量、范围和误判才是正文边界，不传播有害适配、测试攻击流程或规避。 |
| N367 Grokking、N376 MicroCinema、N383 CDA | 可推进，只核新假设下的两种隐式偏置/核近似及实证限制，外观/运动消费者与两阶段预算，及 ImageNet-1K/21K 下 synthetic curriculum 与常规增加预算的受控比较。不能以规模或同类主题直接给书稿结论。 |

代表排除：N14 用已有观测/选择组件做活动预测，整条 pipeline 实验与机制拆分尚无独立反例；N169 是应用形式未阐明新的动作合同；N270 未建立三轴合并以外的新量尺问题，不重计 ROBBIE；N380 未给超出现有自回归协议的独立训练/解码条件；C414 的 MRI 分类为暂缓范围。N382 VIDiff 的具体跨窗 AR state 是仍待定点读原文的歧义，不按标题普遍准入，也不当无贡献而悄悄划掉。Cross 可见的 C416 是一般统计试验推断、C420/438 专用领域、C424 行为统计、C431 超分专用增广，非上述信息处理链的直接增量。

首批和第二批候选不冲销。普通待办仍有本批准确证据、N382 歧义和所列实质 Replace 的独立校准；外部缺口仍按原 §5，不写零、不签完成。
