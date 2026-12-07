# 2025-03-27：首批准入后的作者证据

只对应北京 2025-03-26；原榜日期、具体版本和范围参照 [本日独立准入校准](INDEPENDENT.md)。读实际精确版正文，以下不代独立正式复核或 Books 核准。

## Mist v1

[精确 v1 §§4–6](https://arxiv.org/html/2503.19050v1#S5)，3+2+2=7 深入。固定总 batch、模型和设备 mesh 后，候选计划同时给 PP 层分区、累积步、stage 内的 DP/TP、ZeRO、重计算及参数/梯度/优化器/activation offload。§5.2 的并发估算按本地计算、NCCL、D2H、H2D 的组合估相互降速；仅有依赖允许的时间重叠不意味着不争用链路/内存带宽。§5.3 先采样各 stage 的内存/时间折中，再用带微批首尾和不平衡的跨 stage 模型选配置；这是有限执行模板下的搜索，不是实际硬件全局最优。

Tables 3–4 绑定 L4 24GB／2K context／无 NVLink／100Gbps 与 A100 40GB／4K／有 NVLink／400Gbps，各 2–32 GPU，GPT/LLaMA/Falcon 1.3–22B、global batch 32–512、FlashAttention 真实工作负载比较不拼跨平台峰值。§6.2 明说较强 LLaMA 收益也来自 RMSNorm/RoPE kernel 差别，不能归全自动计划。§6.6 预测误差做均值对齐，且省去部分 optimizer 开销，不能授裸预测绝对精度。仅报告：Ch36 已分别对训练计划、真实通信互扰与方法测量负责；作者局部搜索空间和混合对照不足以改那条通用原则。

## Overtrained Language Models v1

[§§2–4、Fig. 2/6、Appendix B Tables 1–2](https://arxiv.org/html/2503.19206v1#S2)，3+2+3=8 深入。长预训练降低词预测损失，不保证一阶微调后的既有能力和新任务同升。实际开源多个 checkpoint 对每处独立调学习率，用目标任务验证结果择点；OLMo-1B 的配置表是 2.353T / 3.094T，不能把摘要的 2.3T / 3T 写成普适阈值。Fig. 2 三次独立微调的 Anthropic-HH/LLaVA 反侧具有直接可核价值，但 checkpoint 来自同一次衰减路径，不能独立归因只看额外 token。§3.2 同时停止的自训小模型对照让各自 cosine 衰减同到零，主实验 30M；Fig. 6 的最优学习率仍由 ID 验证选择，降低步长有时能减轻已有能力的损失，也会压制新任务更新，不为所有任务所补偿。§4 的双层线性网络、Gaussian 输入、独立奇异值序列只说明可发生性和受限解释；直接注噪不是 LoRA/SFT 普遍机制。支持 Ch28 把选择「交付哪一个基座 checkpoint 给适配」从只看预训练 loss 拆出匹配预算小型 SFT、ID/OOD 与未适配基线各自回归，待非作者核实际 owner 与 PRE，不采固定终点或写 Ch29 的实现配方。

## AdaptiVocab v1

[精确 v1 §§3–5、Tables 2–4](https://arxiv.org/html/2503.19693v1#S3)，2+2+2=6 标准。固定词表容量时从域语料选择高收益 n-token，替换较低使用项；原 tokenizer 先产生旧 token，再递归拆掉撤下项、检查最长合并。输入 embedding 初始化更重组合**末尾**以承接后续，untied 输出头初始化更重**开头**以产生整个新 token；初始化不是真的执行了这些中间 transformer steps，不允许把 tied 表同时照搬两份不同初始化。适配还更新输入、输出矩阵及首尾 transformer 层，其余保冻结；词表及两端矩阵 ID 必须一同发布。Mistral v0.3-7B/Llama-2 7B、单 RTX A6000 48GB / 所报四小时只绑定作者适配；Table 2 History/Mistral 27.9% input saving，未微调的平均 1.56 对 2.84，微调后 2.94；Games 的 2.69 仍低于普通 FT 2.97，Table 4 QA 平均 0.62 对普通 FT 0.64。长度和自动/人评/真实服务成本各自验，不承诺旧语种保持、端到端或任意固定容量收益。

Ch11 原段已有 tokenizer、参数、ID 与适配联合迁移，但未给入口/出口在 untied 模型可承担不同自回归边界的具体例子。此候选 6 分原审至标准；仅在独立确认实际存在这一个长期缺口后，加深 §3.3/§5.1 的初始化前提、均值/指数反侧及目标语言限制，由 Ch11 唯一 owner 书面 PRE，不协同改 Ch12。

## TokenHSI v1

[v1 §§3.1、3.4、4.2、5](https://arxiv.org/html/2503.19901v1#S3)，2+2+2=6 标准。共享角色本体 tokenizer、variable task tokenizer 和 mask 组成统一物理模拟策略；新任务保冻结已有主干等组件，用额外 task tokenizer、零初始化动作 head adapter 和重新训练 discriminator 学组合。§4.2.1 的 follow/sit/climb + carry 从已持箱初态开始，移除走向/拾取而非完整链，且和单/双先验 CML 区分；§4.2.4 的长链另建 height-map tokenizer 并逐技能微调，§5 明说还不是自主。仅报告这条受限训练设计，不将输入形式当任意技能可组合、真实无人工运行或控制安全保证。

## PS3 v1

[v1 §§2–5、7.2、9](https://arxiv.org/html/2503.19903v1#S2.SS2)，3+2+2=7 深入。低分辨率全局一路先得到上下文，高分辨率路径先由轻量辅助特征和目标 prompt/显著性提议区域；同 ViT 仅为选中 patch 生产详细表示，另复用低分辨率 K/V 作全局条件，不是全图编码后在 LLM 入口剪 token。预训练依赖框和局部 caption，进入 NVILA 后以最后文本状态选择区域；可反复跑但隅读取轮数支付全费用。§4.2 固定 729 局部 token 的 756→1512 仅是指定模型/table 的预算证据；粗编码、轻量高分辨特征、选框、跨阶段 K/V 与局部编码不免费。§7.2 Table 7 评 recall 取自动标签的留出切分，不能推出真实关注域无漏；§9 列丰富细节图像及框/文本质量与合成标注限制。仅报告：对 Ch23 已区分视觉 encoder 前筛与 LLM 后剪这一判断给一条图像实证，不将模型配方或 4K 预算口径修成通则。

## CalibQuant v2

[v1 §3.3](https://arxiv.org/html/2502.14882v1#S3.SS3) 已能分组低位；[精确 v2 §§4–5/Fig. 3/Table 4](https://arxiv.org/html/2502.14882v2#S4) 是重要修订、不重复评分。逐 channel 保存量化 scale/bias，Eq.6 将 key 的恢复代数搬到当前 query，以同一量化 K 的实数点积等价，不等于与原浮点 K 等价或硬件原生 1-bit。另用 Eqs.7/8 对视觉 KV 的 pre-softmax 分数做 affine 校准；若对全行施加，公共加性项在 softmax 抵消、只有斜率留影响；若只校准低位视觉子集，平移影响视觉/其它 token 相对竞争。§4.3 明说 cache 只部分量化，正文不足以签同一全行实现与边界（例如退化区间），不把两种解释混写。固定 1-bit 在 Table 4 校准 CIDEr 1.231 vs 未校准 1.194，但 value 去逐通道的 SPICE 0.235 优于 0.231。§5.4 逐额定显存为各方案选最大 batch，3328/8192 视觉 token 和 InternVL2.5-8B/26B 的同容量 decode 吞吐不是等 batch、通用模型或完整请求；保闭环质量、packing/转换及配置代价，不将吞吐倍数写入 Books。仅报告具体校准的反侧和实现留白。

## RayFlow v2 排除

前一窗 Seed 卡归属不改；本窗原榜的 [v2](https://arxiv.org/html/2503.07699v2) 与 [v1](https://arxiv.org/html/2503.07699v1) 实取后差分，归一段落、标题、图注只变 Appendix 中最小化 variance 的命题结尾的术语拼写；补看同一推导与评价段无影响，不重计研究家族。源目录上刊卡、arXiv 更新和真正机制变化不混计。
