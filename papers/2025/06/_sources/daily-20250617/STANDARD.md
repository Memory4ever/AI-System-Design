# 2025-06-17 Daily 后批标准证据

依据 [Research 合同](../../../../../docs/RESEARCH_CONTRACT.md)的 5–6 分标准证据边界；所有下列材料均为 arXiv 精确 v1，日期字段单独见[主来源记录](RESEARCH_20261123.md)。评价为作者报告，未重跑模型/GPU 或部署。

<a id="r-11418"></a>

## 11418 Chelsea：KV cache clustering

[arXiv v1](https://arxiv.org/html/2506.11418v1) · 2 + 2 + 2 = 6

§5、§7 Table 2–4/Appendix D：保留 sink 与近期 token，块内交错划分选相似对，代表 KV 按簇合并；交错划分最优限所定义匹配成本，不是贪心选边或全局语义最优。Transformers BF16、16 个 sink/64 个近期 token、默认块长 256，LongBench 对照 StreamingLLM、SnapKV、CaM 等。Table 3 的 Llama-3.1-8B-Instruct、64K 输入、20% cache budget 比较 Full 时 TPOT 降低但 TTFT 略增；切勿把仅解码时的一项改善当端到端倍率或在线 SLO。

仅报告：合并质量依赖当前模型、历史冗余和准入配置。

<a id="r-11498"></a>

## 11498 Lag-Relative Sparse Attention

[arXiv v1](https://arxiv.org/html/2506.11498v1) · 2 + 2 + 2 = 6

§3–4 Figs.2–4：分块推进，基于滞后窗口挑选 top-K KV，使训练时看到与压缩推理近似的历史。Qwen2.5-1.5B-base 的 32K 拼接增强 QA 与同料 full-attention 微调比较，训练 loss 略高而 RULER QA 侧有受限收益；QA 子任务和整体合成任务不能混为同一扫描，也未覆盖任意冻结模型及 GPU 实际时延改善。

仅报告：合成时序与 1.5B 单配置不足改写一般稀疏机制。

<a id="r-11769"></a>

## 11769 Long-Short Alignment

[arXiv v1](https://arxiv.org/html/2506.11769v1) · 2 + 2 + 2 = 6

§4–5 Tables 2–6：在共享后缀位置比较不同长度条件下的分布，将 misalignment 加到交叉熵。Llama2-7B、CLEX 等位置适配与 RedPajama-Book/PG19 的 4K→LongBench-E 切片和 8K 微调设置分开；较大正则权重有退步，早放证据和需要利用被截前缀的任务不能被一致性假设抹掉。未证明输出对全部历史裁切不敏感。

仅报告：正则只在有限长度任务与位置适配下测试。

<a id="r-11728"></a>

## 11728 Mixed-Precision Matrix Multiplication

[arXiv v1](https://arxiv.org/html/2506.11728v1) · 2 + 2 + 2 = 6

§§3–7：重点是打包、微块形状与 INT 混合精度指令怎样一起改变内积吞吐，不只是换 dtype。x86_64、ARM、RISC-V 节点的代表性视觉/NLP GEMM 形状，CPU 路线（Orin 不使用 GPU）；RISC-V 8 核只有 4 个 IME，另报 4 核配置。微核与低精度数据体积的收益耦合；不证明 GPU 对比、在线量化精度或端到端 LLM 成本率。

仅报告：保留多类 ISA 的 microkernel 证据，不写成硬件或模型普遍对比。

<a id="r-11431"></a>

## 11431 TruncQuant

[arXiv v1](https://arxiv.org/html/2506.11431v1) · 2 + 2 + 2 = 6

§V Tables I–III/Fig.7：以匹配截断的量化感知训练改造 Any-Precision/相关框架，部署用高位权重降精而非重训每个档位；首尾层不是同一截断人口。CIFAR-10/SVHN/ImageNet 比较普通 QAT 权重硬截断，低 bit 下精度多切片恢复；训练校准、档位尺度、切换与硬件能耗须一起计，不证明 chat LLM W/A 或任意可在线切换。

仅报告：边缘视觉档位的局部证据。

<a id="r-11389"></a>

## 11389 Curriculum-Guided Layer Scaling

[arXiv v1](https://arxiv.org/html/2506.11389v1) · 2 + 2 + 2 = 6

§§2–4 Figure 1/Table 3/大模型结果：复用早期层，增加深度时推动语料从较简单到高复杂。GPT-2-small 与 1.2B Llama 形态分开；计算量匹配的 1.2B、`N1=8` 切片在 PIQA 优于基线，但 randomized baseline 拥有更低 Pile 困惑度。匹配预训练 FLOPs 不自动计入数据难度分级与选参；只支持该训练调度分支。

仅报告：任务准确率与困惑度不一致，不替代随机混合和完整深度基线。

<a id="r-11300"></a>

## 11300 Beyond Random Sampling

[arXiv v1](https://arxiv.org/html/2506.11300v1) · 2 + 2 + 2 = 6

§§3–4：CulturaX 英文子集，比较随机打乱与压缩率、词汇多样性、可读性等六种排序信号；严格排序的多数收益集中在前约 4B token，中后段会收敛，随机尾段作为暖启后的不同分支。10B pacing 对照与各信号并非全部提高，并须计分桶/采样与分布漂移；不能由早期曲线批准大规模全程 curriculum。

仅报告：数据顺序与训练时钟的受限对照。

<a id="r-11480"></a>

## 11480 LearnAlign

[arXiv v1](https://arxiv.org/html/2506.11480v1) · 2 + 2 + 2 = 6

§§4–5 Tables 1–3：先子集暖启，再基于梯度对齐及可学性选择训练样本；包含额外梯度估计、rollout/判分成本。Qwen2.5-1.5B-Instruct 的 GSM8K 1,000 题 77.53%，全数据训练 77.04%；另有 Qwen2.5-Math-1.5B 的 MATH/AMC 切片，不能由少样本或约 0.5 点差直接推整个 post-training 省时或跨域稳定性。

仅报告：对数学 verifier 和暖启分布的局部筛选证据。

<a id="r-11442"></a>

## 11442 ReVeal

[arXiv v1](https://arxiv.org/html/2506.11442v1) · 2 + 2 + 2 = 6

§§2–3 Table 2：训练先将自产功能测试与参考解核验，再把执行反馈用于修订，增量代码正确性给 generation 回合、有效测试给 verification 回合奖励。LiveCodeBench 对照 single-turn RL 与外部 critic；测试时没有参考实现，测试质量回归及新增轮次的计算/延迟仍需验。仅限普通功能正确性，不把自测通过当真实环境执行授权。

仅报告：训练 gold 过滤与部署自测不等价，现有结论不批准自动评审。

<a id="r-11440"></a>

## 11440 AbsenceBench

[arXiv v1](https://arxiv.org/html/2506.11440v1) · 2 + 2 + 2 = 6

§§2–4/7：同轮给原文与编辑稿，根据被删元素集合打分；比较 14 个 API 模型，三领域合计平均 5K token 的上下文，PR 切片最高仅 40.0% F1。外显空位与提示变形改善只支持该任务读法，不能由失败倒推出 attention 无法表示缺失，也不把 reasoning token 成本忽略。

仅报告：用数据说明检索召回不能替代缺口验收。

<a id="r-11571"></a>

## 11571 VFaith

[arXiv v1](https://arxiv.org/html/2506.11571v1) · 2 + 2 + 2 = 6

§§3–4 Table 2：644 个编辑对照、由模型辅助生成线索与图像并做筛选，分开 raw/edit accuracy 与 repeat 行为。受控改图提供对锚定视觉证据的干预，但生成器会改变编辑难度、图像自然度及视觉细节，不推出模型记忆或内部因果过程；评价需支付编辑、核标与配对回归成本。

仅报告：编辑对比能诊断不一致，不证明过程忠实。

<a id="r-11763"></a>

## 11763 DeepResearch Bench

[arXiv v1](https://arxiv.org/html/2506.11763v1) · 2 + 2 + 2 = 6

§§2–4 Fig.2/Table 1：100 个专家问题、22 个主题；RACE 用按题加权准则和参考报告，FACT 去重逐 claim 检查网页支持。作者样本中 Gemini 2.5 Pro Deep Research 的有效引用数较多，Perplexity 的引用准确率较高，显示不能混两个量。网页提取失败、引用内容漂移、judge/参考偏好与商业模型快照未可复现限制排名。

仅报告：拆指标的案例证据，不采用产品总排名或裁决合同。

<a id="r-11928"></a>

## 11928 LiveCodeBench Pro

[arXiv v1](https://arxiv.org/html/2506.11928v1) · 2 + 2 + 2 = 6

§§2–3/7：Codeforces、ICPC、IOI 题按难度、认知类型和失败样例诊断，使用可执行单测和专家核查。无外部工具设置下最佳模型中档题约 53% pass@1，难题为 0%；工具增强和人类对照不能等同预算，竞赛解题也不是仓库修复能力。

仅报告：阈值与模型身份绑定赛事题集，拒绝通用人机排名。

<a id="r-11578"></a>

## 11578 COPE：规划与求解交替

[arXiv v1](https://arxiv.org/html/2506.11578v1) · 2 + 2 + 2 = 6

§§4–5：小模型先尝试，响应一致性不足时加入计划交换与比较，必要时仍回大模型求解；用数学/代码基准与同题级联 fallback 比 accuracy/调用成本，n=8 和两个阈值需固定。计划正确性并非一致性证明，多轮调用、并行生成、模型和报价差异都影响价格/延迟等价。

仅报告：有限调用预算下的一个角色分配策略。

<a id="r-11261"></a>

## 11261 Gondola

[arXiv v1](https://arxiv.org/html/2506.11261v1) · 2 + 2 + 2 = 6

§§3–4/6：RLBench/GemBench 31 种训练变体，四相机 256²，比较坐标框与 mask、是否读历史。历史计划提升 L2/L3，但长程 L4 因历史分布移位而退步；Fig.4 示正确高层计划仍可执行失败。模拟器低层运动规划、遮挡和 25 步上限不能推真实机器人可靠性。

仅报告：只采用计划/执行接口与反例，不迁移实体安全保证。

<a id="r-11558"></a>

## 11558 DaMO

[arXiv v1](https://arxiv.org/html/2506.11558v1) · 2 + 2 + 2 = 6

§§3.1–3.5/4：视频帧与 30 秒音频分别编码，层次融合后以多阶段训练把时间对齐过渡到视频问答；Charades-STA/ActivityNet-Captions 比较还额外做任务格式 LoRA，不能把分数全归 fusion。更大的 LoRA rank 有退步，VCGbench 时间侧优而其他维度普通；训练料制备与跨模态同步仍有代价。

仅报告：受支持的是时序定位，不是通用更好或低推理成本。

<a id="r-11712"></a>

## 11712 SymMPO

[arXiv v1](https://arxiv.org/html/2506.11712v1) · 2 + 2 + 2 = 6

§3–5 Tables 1–2：同一图像条件下用配对响应使 DPO 的条件归一项可抵消，镜像条件另做 margin 一致性和 anchor 约束。LLaVA-1.5 7B/13B，21.4K image-prompt 池；用同配置 DPO/mDPO 对照，并替换 HallusionBench judge。大多数切片有益，细粒度描述仍弱，反事实图与偏好标注成本不是免费，不能声称消除视觉幻觉。

仅报告：依赖该视觉偏好制备及局部评测。

<a id="r-11924"></a>

## 11924 MoAI：图像与几何联合生成

[arXiv v1](https://arxiv.org/html/2506.11924v1) · 2 + 2 + 2 = 6

§§3–4：初始视图经几何预测并 warp，再以图像与几何两个扩散补全分支完成新视角，注意力蒸馏/传入用于约束配准；另有 mesh 邻近提示过滤。插值与外推测试不能混，预测初始几何和跨分支读数都可能在遮挡或域漂移下放大错位；这是新视角与几何生成，不是持续世界状态或动作预测。

仅报告：在对应重建/外推协议保留证据，不设 World Model 新节点。

<a id="r-11550"></a>

## 11550 Multimodal Data Remixing

[arXiv v1](https://arxiv.org/html/2506.11550v1) · 2 + 1 + 2 = 5

§§3–4：先联合暖启，按单模态预测差选择和重组再交替训练；CREMAD、Kinetic-Sounds 等由 ResNet-18、两张 RTX 3090、三个 seed 局部验证，对照既有融合、重采样和梯度方法。没有新推理模块不等没有训练开销；样本切分和重新组批不支撑任意音视频 foundation 模型。

仅报告：小模型上的训练 batch 干预证据。

<a id="r-11976"></a>

## 11976 视觉到语言特征空间的 SAE 探针

[arXiv v1](https://arxiv.org/html/2506.11976v1) · 2 + 1 + 2 = 5

§§3–4：CLIP ViT 256 个视觉 tokens 接冻结的 Gemma-2-2B-it，只改变 adapter，从 GemmaScope 多层读重建误差、稀疏度和描述；与 logit lens 可见层/图文任务表现交叉。冻结是隔离设计，不代表特征标签等于因果过程或端到端训练也是同一表示；训练和探针构建仍费。

仅报告：探针范围限冻结小模型的受控映射。

<a id="r-11378"></a>

## 11378 Diffusion Stochasticity：KL 分析

[arXiv v1](https://arxiv.org/html/2506.11378v1) · 2 + 1 + 3 = 6

§§3–5：固定加性噪声的 forward SDE、Lipschitz score 和分布 log-Sobolev 条件下比较 PF-ODE 与有随机性的反向过程，精确 score 时 KL 可收缩；近似 score 时误差结构与权重决定结果。500 步 Euler/Euler–Maruyama 简单分布模拟、刻意选很小的终止时间展示初始误差，不等常规图像生成设置；不能批准任一 SDE 必胜或端到端成本优势。

仅报告：条件化理论反证，不改实际采样统一默认项。

<a id="r-11672"></a>

## 11672 D-MoLE

[arXiv v1](https://arxiv.org/html/2506.11672v1) · 2 + 2 + 2 = 6

§§4–5：按任务重分配 LoRA 层并用梯度课程调模态更新，CMIT 九任务比固定稀疏/稠密专家与保留正则，训练参数约束相同不保证数据、累计实际 FLOPs 或 online 遗忘可比。部分任务/配置非单调，泛化域和逐任务复训练费用不由参数量消除。

仅报告：持续学习任务序列和预算受限。

<a id="r-11784"></a>

## 11784 GPLQ：先激活再权重

[arXiv v1](https://arxiv.org/html/2506.11784v1) · 2 + 1 + 2 = 5

§3.2/§4 Table 4/6：保持权重 FP32，先对激活做 per-channel 对称 4-bit 短 QAT，PCA 教师特征约束一轮更新，再做权重量化；ViT/Swin 的 ImageNet、COCO 和线性探针与联合 QAT 比。PCA/教师预处理与 8 卡训练不是免费，线性探针收益与 kernel 实际部署速度不能互推。

仅报告：仅 ViT 路径，不外推到语言 Transformer。

<a id="r-11595"></a>

## 11595 EasyARC

[arXiv v1](https://arxiv.org/html/2506.11595v1) · 2 + 1 + 2 = 5

§§2–3：给堆叠的示例输入/输出网格与文本任务、要求输出可对拍目标；公开/开源及闭源 VLM 用温度 0.5 且每题一采；连较强模型也常不能取最大连通块。失败既可来自视觉定位也可来自输出序列化，无法证明一定需要额外视觉 test-time compute。

仅报告：受限诊断，不接受对通用视觉推理的单一裁断。

<a id="r-11555"></a>

## 11555 RAG+：知识与用法示例双检索

[arXiv v1](https://arxiv.org/html/2506.11555v1) · 2 + 1 + 2 = 5

§§3–5：为知识片段构建相配用法，推理同时检索事实与示例，比较仅示例、传统 RAG 与较大 reranker；有数学推理和领域切片。双语料与人工/合成示范制备、额外上下文和外部 rerank 均计费；来源支持与示例可迁移性不能合并，不把领域答题指标当部署或医疗结论。

仅报告：案例辅助的条件证据，不迁入医疗应用或保证。
