# 2025-04-15 后批正式证据

只处理北京 04-14；后批身份、分数及准入理由见 [DISCOVERY](DISCOVERY.md#后批定点准入与排除)。以下是作者必要域实读，请非作者核后批准入、证据与 Books；未复现、未执行安全测试。未给精确实现条件时不推断。

## SEAL v1

[精确 v1 §§2–5](https://arxiv.org/html/2504.07986v1#S4)。作者用带分隔的执行、反思、转换段，抽终端位置隐藏表征，以训练样本的分类均值差构造方向，并在生成时仅对相应段边界 hidden 加偏置，不是直接把所有反思词禁掉。位置/任务可分与调整后的结果不等每个思考类型是错误的原因。Table 1 的 R1-Distill-Qwen-1.5B 在 MATH-500 同基座原始 67.0%、4,526 tokens；词元惩罚两类 76.6%、3,340；SEAL 78.0%、3,154。§4.1 报默认从 MATH 训练集抽 1,000 例提取方向，§5.1 的 MATH-500 是同域测试；Table 1 表注未澄清样本关系，不断言测试子集参与，也不据此证明无重合。Table 3 另报匹配原型上的墙钟；不能用 Table 1 的 token 数换算墙钟。采样、切段、提取、层和幅度校准、运行时 hook 均付费。Books 仅报告：现有 Ch20 已分生成预算和行为干预，下结论的只是这组基座/方向和评价人口。

## CDM-QTA v1

[v1 §§II-B、III-B、IV](https://arxiv.org/html/2504.07998v1#S2.SS2)。冻结矩阵仍参与反传，不是只执行两个小 LoRA 因子。作者把权重按张量、激活/梯度按 channel 或列量化到 INT8；较短文本、长图块、窄 LoRA 维度形成不同矩阵形状，用外积/权重驻留等模式择流。结果依靠 45 nm FreePDK RTL 综合、CACTI SRAM 估计及 SCALE-Sim 启发的周期模拟，图像质量是受限生成例，不是端侧实硅墙钟或普遍收敛。量化 scale/梯度精度、模式重排与未覆盖操作单列；Books 仅报告，不将该 Custom Diffusion 试例写为任意 low-rank 微调后端能力。

## Reasoning LLMs as MT and Summarization Evaluators v1

[v1 §§3–5、Tables 1–2](https://arxiv.org/html/2504.08120v1)。人类分数关联按任务与层级验收。SummEval 中 R1 平均 Kendall τ 0.351 vs V3 0.399，consistency 却 0.565 vs 0.331；WMT23 R1 英德段级 Pearson 0.364 vs V3 0.490，但系统级排序 0.908 vs 0.904，不能串成统一胜负。o3-mini 的 reasoning effort 是同一系列可调条件；生成的 reasoning tokens 与分数相关不能证明独立因果，更不把不同基座或蒸馏规模拼成对照。更多 token/等待须成本化，两个固定评价任务不代真实用户体验。Books 仅报告：Ch66 已分 judge 一致性、评价维度与泛化，保此具名反侧。

## Harnessing the Unseen v1

[v1 §§3–5、Figs. 2–5、Table 1](https://arxiv.org/html/2504.08202v1#S4)。I-WhoQA 以无上下文能答作内部知识操作代理；HotpotQA 一组支持段、一组相似但不足的段，STRING 相对 RoPE 在前者好、后者退，不证明模型必然从哪个权重单元取答案。Hybrid NIAH 先要模型使用 I-WhoQA 的答案本体，再取与该实体对应的合成事实；加入干扰，评估 greedy、不同插入深度和 32/64 生成上限。Llama3.1-8B hybrid 随随机事实 0→3 为 92.97→67.47（32 上限），普通单针仍高；64 的结果另列。条件筛样、干扰词和输出协议影响结论。Books 仅报告，Ch22 的生产评估已有不同任务、位置和资源分层；新基准的内部知识是代理而非一般溯源测量。

## Jupiter v1

[v1 §§IV–VI、Tables III–VII](https://arxiv.org/html/2504.08242v1#S4)。Prefill 将同一输入切成因果子序列，在层切流水上依赖前块 KV；按设备算力/传输联合选层切与序列切。Decode 的 outline 另生成提纲，把各点变为共享已有 prefill KV 的分支批次，再拼回答；各分支内用 Medusa，不能由其 verifier 保证提纲拼接和原串行答复同分布。混合设备及链路需重新 profile。§VI-E Table V 同质环境 A 上 Llama2-13B 相对 naive 的最高 3.9× 仅解码消融；去提纲 2.0×、去 speculation 2.4×；§VI-B 的端到端不同基线不能混到这一行。Tables VI–VII 是 GPT-4o/LM judge（不是人工真值），§V-B 对数学/代码的串行依赖与短答可退到顺序生成。额外提纲、复制的分支请求/KV、生成和重组都计。Books 已有覆盖：Ch48 从 accepted progress 分到账面时间和严格 verifier；[Ch76 长文 outline 段](../../../../../books/part-07-agent/76-rag.md) 已把独立分段、跨段一致性和返工交给各自 consumer。固定边缘硬件组合及特定提纲质量只报告，未获把质量拼接归给 verifier 的证据。

## Seaweed-7B v1

[v1 §§3.2–3.5、4.2/Table 4](https://arxiv.org/html/2504.08685v1#S3)，[当窗历史作者 PDF](https://web.archive.org/web/20250414030150id_/https://seaweed.video/seaweed.pdf)。§3.4 图/视频混训按序列长查离线运行时间画像，以架构和算子实效替 token/FLOPs 直接等比；该画像的代表性仍取决于实际任务组合。报告合计 665k H100 小时、38% MFU 不由该单项独占。§3.3.2 的图生视频反例是相同条件首帧不应受到正负偏好分离，作者保首帧 diffusion loss，把 DPO 留给后续 latent；报告未给从首帧反侧独立拆开的推广定律。单 H100 的 Wan 2.1 14B 100 NFE 与本模型 7B 12 NFE 都计 encoder/VAE，但不是等模型、等 NFE、等质量或用户工作点。Books 仅报告：Ch36 有基于 profile 而非代理分摊的机制；首帧调整是具名配方/反侧，未机制分离验收。

## SWE-PolyBench v1

[v1 §§3–6、Table 6、App. A.2](https://arxiv.org/html/2504.08703v1#S5.SS2)：2,110 个实例/21 仓，执行评估检查原测试及新测试；另把参考与候选 diff 的文件集合和最深 CST 路径做 precision/recall，包括修改 class/function 级别，而非计算相同文本。Table 6 同 Sonnet 3.5 的 Java 文件 recall：SWE-agent 51.6%、Aider 41.7%，precision 顺序反转为 58.5/65.1%；该表不是测试通过率。§5.1.1 的 Python 限制属于原 Agentless v1.5.0 的定位流程；扩展后的 Agentless-PB 在 Table 6 列有 Java、JavaScript、TypeScript、Python 的 file recall（29.5%、23.4%、17.5%、60.9%）。定位指标惩罚行为等价但结构不同的补丁，且从最终 diff 无法恢复检索过程，harness 也不授生产安全或维护性。Books 仅报告：Ch66 已要求执行结果与参考覆盖独立验收，此处 CST 是限定仓库与参考集的诊断而非正确性门。

## ModernBERT vs DeBERTaV3 v1

[v1 §§3–4.6、Tables 1–2](https://arxiv.org/html/2504.08716v1#S3)。ModernBERT-CV2 与 CamemBERTaV2 使用同一 tokenizer 和同源法语语料；训练目标（MLM vs RTD）、累计 token 量和执行栈仍未配平。Table 1 的 QA F1 为 81.34 vs 83.04；HQ 过滤语料并无全指标反转。作者 1T ModernBERT 的 1,300 H100 GPU-hours vs CamemBERTaV2 约 275B 的 2,700 GPU-hours 不作相同 token 比率，并另把 8,192 context extension/cooldown 当配置变更。仅报告样本效率与 GPU 小时可反向，不由共享语料及 tokenizer 推某个组件的独立因果或普遍架构优劣。

## SWAN-GPT v1

[v1 §§2–3、Tables 2/5、App. A](https://arxiv.org/html/2504.08719v1#S2)。512-local SWA-RoPE 提供近位置信号，按 1:3 插入全局 NoPE；动态 logits scale 施于全局 NoPE，§2.2 的 scale 拟合是 1K 训练设置/200 篇 32K 文档的单独实验，不是 §3 的 from-scratch 1B/1T/8K 配方。后者 RULER 8K 52.4、32K 36.9、256K 14.9；RoPE 对照超 8K 的表格写 NA，不能给它补零。App. A 的 0.5B 单针消融，global_start 同结构 8K 有/无 scale 0.957/0.171；优于顺序成块的某些配置，不等所有任务或层比例最优。同质量/长度的全局计算、KV、scale 校准另费。Books 仅报告受限联合实证；Ch22 局部与全局分工及生产有效容量已分开，不能把本表与 vLLM / Llama4 默认切换拼作同算法。

## DocAgent v1

[v1 §§2–4.4、Tables 4–5](https://arxiv.org/html/2504.08725v1#S4.SS4)。Navigator 近似拓扑顺序，已有依赖先出注释并交下一 consumer；Reader/Searcher/Writer/Verifier 分工不能把“能找到实体”转为注释整体为真。按 Table 4 的 Overall 列，有序对随机的 judge helpfulness 为 GPT 3.88/3.44、CodeLlama 2.35/2.18；§4.4.1 正文另写有序组 3.69、2.39，互不一致，只保两处方向一致的有限 helpfulness 对照。Table 5 随机抽 50 个组件，GPT 显示计数相除为 187/224≈83.48%、164/166≈98.80%，与表列 94.64%/86.75% 不符且方向相反；不采纳存在率提升方向，不拿自行还原的分母替代原定义。额外抽取/搜索/上下文搬运和重判仍计费。Books 仅报告：Ch82 已有依赖、分角色、交接与独立 verifier，本文相对顺序的 docstring 观察不认证一般多 Agent 拓扑。

## Steering CLIP with SAEs v1

[v1 §§4–7](https://arxiv.org/html/2504.08729v1#S4)。同 CLIP ViT-B/32 的残差流按层、patch/CLS 对照，用一般图像与任务特定图像产生不同字典；以指定概念的影响与其余输出的选择性来验实干预，不能用重建疏度或存在 10–15% 可操纵方向代全局概念因果。图像分布、介入层、概念/标签选择和冻结 backbone 均限定比较；中层的反侧只支持这几个数据集上的干预可用性，额外激活采集/训练字典/feature 选择与推理操作计费。不复现对抗输入。Books 仅报告跨层结果，与 Ch23 依据具体消费者独立验证表示一致；不把单数据集 feature 或防守结果作为通用保证。

## ARD 的 Meta 公开与正文

[官方 04-14 技术卡](https://ai.meta.com/research/publications/autoregressive-distillation-of-diffusion-transformers/)直接给日级公开、方法摘要、作者和论文下载链接。现签名 CDN 下载未取到，未绑定当日 PDF 字节；下列机制和表格核的是[CVPR 论文 §§3–4](https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Autoregressive_Distillation_of_Diffusion_Transformers_CVPR_2025_paper.pdf)及[同族后发 arXiv v1](https://arxiv.org/html/2504.11295v1#S3)，不是用后者推早发。teacher ODE 轨迹提供训练目标，block-causal mask 让同一图的跨噪声步输入不看未来；部署喂自产中间状态，始终带初始噪声，历史只进前若干层，后层处理当前状态。Table 1 DiT-XL/2 4 步、同回归损失的 Step Distill vs ARD-6 FID 10.25→4.32、64.80→66.34 ms；1.84 有额外 discriminator loss，不算仅历史带来的收益。算上 teacher 轨迹制备、训练、历史驻留；非任意 solver、视频流或线上服务界。Books 仅报告的是同图噪声轨迹的特定消费方式；Ch24 已分训/推自产历史与去噪的层内费用，不能把同图轨迹错进跨帧历史或 KV 维护。

## Block Verification v3 重要修订

[v2](https://arxiv.org/html/2403.10444v2) 的机制不重审；[v3 §6.2 和 App. D.1](https://arxiv.org/html/2403.10444v3#S6.SS2) 是新增实证。§6.2 的 Vicuna-7B-v1.3 / 68M、单 H100、batch 1、max generation 1024、γ=8：T=1 的 Table 2 明列 1.27×→1.34×、相对改进 6.07%（正文上界文字 6.7%，不代该行），块推进 2.79→3.04；不外推至 greedy T=0。App. D.1 Table 5 在 PALM-2-S / XXS、batch 8、γ=8、两候选的 SpecTr/SpecInfer 中，GPT Prompt 的 SpecTr 块推进 3.898 > BlockV 3.715，报告 wall-clock speedup 却 1.290 < 1.381；不是同 §6.2 的 GPU/模型对照。LM1B 的逐轮 greedy 3.30 对普通 BlockV 3.49 是沿用反侧：[v2 App. C.1 Table 3](https://arxiv.org/html/2403.10444v2#A3.T3) 已有，v3 移列 App. C.1 Table 4。后续 target 条件分布会被拒绝步骤改写，单步界不能推出多轮最优。仍需验证与实际代价同行；Books 已有覆盖，Ch48 的成本式及多路径段明确已有同类吞吐反例、以及单一类内局部理论不能授整个服务最优。保存原家族和精确修订，不重复评分。
