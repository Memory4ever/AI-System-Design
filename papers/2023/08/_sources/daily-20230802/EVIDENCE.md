# 2023-08-02 Daily：确版证据底稿

作者审阅，不是独立回执。日期均指北京时间公开日；[原榜和版本钟](./DISCOVERY.md)记录了原始时区及事件种类。以下是原文方法与直接证据的定点审阅，未运行代码、复现实验或验证生产效果。除明确另列的训练配置外，服务并发、请求长度组合、SLO、端到端部署成本未披露或不适用于非服务实验。

## 首批四篇

### [The Hydra Effect v1](https://arxiv.org/pdf/2307.15771v1)

§2.1/2.4/2.5、Fig. 2–3 与 §4/Fig. 7：约 7B 的 Chinchilla 同系、无 dropout 的模型，在 CounterFact 的 factual-recall prompts 中，以其他 prompt 的 activation 作 resample ablation（15 个替换来源）。比较原前向里逐层输出对 clean-run 最可能 token 的 centered logit 直接贡献，与干预后最终 logit 的总变化，而不是拿 accuracy 对 logit。Fig. 3 样例里删除较早 attention 输出后，较晚 attention 的同目标 logit 贡献上升；全层 CounterFact 热图检查这种现象是否仅存在于示例。后段 MLP 的反向贡献变化可部分抵消，不能与后置 attention 的正向替代混成同一种机制。被干预层未必处处完全补偿，替换方差显著；不证明丢掉的表示被完整重建，亦不允许据小消融总效应做剪枝。Ch5「从可读出到机制」已明确天然使用、干预必要性与其他路径补位不同；原文提供针对性实证，不需改书。

### [A Theory for Emergence of Complex Skills v1](https://arxiv.org/pdf/2307.15936v1)

§3 Definition 2/4、Assumption 3：一个 skill cluster 内，文段以 `k` 个独立抽取技能构成统计测试，CLOZE 的平均损失需与总体 next-word excess cross entropy 同阶；答错计给该段所有关联技能，是保守代理而非自然任务中逐技能归因。§4 Theorem 5 的随机二部图边界只保证坏文段比例为 `theta` 时，在给出的熵不等式满足下，至少 `1 - alpha` 比例技能的坏相邻边不超过 `beta * theta`。§6 Lemma 7/Corollary 8 对 `k'` 元组的比较用的是损失由 `delta` 降到 `delta / k'` 后同一形式的性能曲线，不是同样的 loss/参数量就能给相同保证；§7 加权推广要求单个文段的权重相对坏集足够小，多 cluster 时不知道各 cluster 的收敛速率。§8 仅用预训 ViT-CLIP 上的四格 MNIST 组合、103 个部分标签训练样本和留出原图组合示意隐式监督，不是语言模型缩放实验。Ch7「Loss 曲线不能直接推出具体能力」保留原判断：该理论是值得报告的有条件桥梁，不足以改出部署能力预测公式。

### [MovieChat v1](https://arxiv.org/pdf/2307.16449v1)

§3.3–3.5/Algorithm 1、附录 B：短时固定 FIFO 8 帧、每帧 32 token；逐出批按相邻帧视觉相似度合并，附录报 consolidated memory 设置 64 tokens。全局查询只读长期表示；breakpoint 再拼接近窗与当前片段，而非用同一压缩表示承担局部定位。64 是该设置，不能推广为任意视频长度下系统总显存常数。§4/Table 1 的短视频开放式 QA 用 ChatGPT 判断和评分（附录 A，基线自 Video-ChatGPT）：MovieChat 在 ActivityNet-QA 的准确率 51.5%，该表 Video-ChatGPT 35.2%；在 MSVD-QA 61.0% 低于其 64.9%，不能宣称全任务领先或同一硬件/取帧/推理预算加速。§4.2 的万帧案例不是长视频基准，没有以同预算对照隔离合并代价和远处细节失真。Ch23「Rate、distortion 与下游容量必须联合选择」已经要求按消费者和信息保真验收；本次保留作局部工程实例，不从 v1 追加长视频定量结论。

### [ToolLLM v1](https://arxiv.org/pdf/2307.16789v1)

§2.2–2.3 把 API 文档及任务构造、教师搜索出的解题轨迹、学生训练拆开；§3.2 Table 3 在 ChatGPT、每种 1,000 个合成指令下，对照近似等 OpenAI 调用数的 ReACT@N，平均通过率 39.94% 对 48.75%。这不是相同 token、工具次数或端到端成本，也不把表 3 的教师搜索消融当学生训练因果消融。§3.3 Table 4 主表输入真值 API 集并分开 unseen instruction/tool/category，Table 5 才换实际 retriever，并另比搜索策略和 LoRA；不同表的 win rate 参照不同。§3.1 自动裁判与人工偏好对照只建立该样本的相符性，不等外部环境完成、安全、权限或长期成功。作者 [仓库日期](https://github.com/OpenBMB/ToolBench)明确早期制品和论文分列。Ch78「Tool Discovery 与选择」「Evaluation 与 Observability」现有章节分层涵盖候选可见、调用/执行与结果证据；将这个早期同预算设计留在报告，不以榜单比较替换运行时契约。

## 两项重要修订

### [Lost in the Middle v2](https://arxiv.org/pdf/2307.03172v2)

[v1](https://arxiv.org/pdf/2307.03172v1) Appendix B/C 已有随机重排检索干扰项和 GPT-4 子集；v2 Appendix B/Fig. 16 才将困难检索干扰项换为随机 Wikipedia 文档。§3 给定同一类多文档 QA 流程并移动正确证据位置；更弱干扰下模型绝对表现改善，但中部下降仍见，不要求每一模型曲线同形。可能靠词面重合识别答案文档，不证明模型在干扰与取用两阶段各自失败的真实因果机制，不从图读无误差点值。新增 Appendix F/G 另给长度与原主实验分项证据，不冒充新机制。Ch75「为什么全塞进去会失败」已要求在同证据集上独立测放置且不以更平曲线宣布无损；新的随机干扰对照留在本报告，当前不需改书。

### [Diffusion Objectives as the ELBO v4](https://arxiv.org/pdf/2303.00848v4)

[v3](https://arxiv.org/pdf/2303.00848v3) §3/§5 已有单调权重的增噪 ELBO、训练日程作为重要性抽样及 ImageNet 64×64。v4 §6.2、Table 3/4、Appendix H 的新增是高分辨率比较；在 128×128 的 class-conditional U-ViT L、v-prediction、作者所述 128 TPU-v4、batch 2,048、512 步 DDPM 评价设置下，不带 guidance 表中 eval FID / IS 从基线 3.23 / 171.9 到 adaptive + shifted sigmoid 3.41 / 183.1，再到 adaptive + EDM-monotonic shifted 2.88 / 171.1。FID 越低、IS 越高，两指标并不共序；checkpoint 按 FID 选择，IS 的误差条不当作跨训练 seed 的显著性，不能只归给日程或权重的单一变化。Table 4 还分有/无 guidance，不能混用。Ch24「反向核、训练权重与采样支持的局部改写」已区分总体权重与训练抽样及质量边界；新增条件对照留在本日报，不为个例重复书里机制。

## 定点补检证据

### [UniAP v1](https://arxiv.org/pdf/2307.16375v1)

§3.2–3.5 把阶段分派与层内选项共同建成 MIQP，约束设备和显存、以估计代价选择候选并复测，不是对所有 placement 或实际运行时间的最优证明。§4 Tables 1–3：8 张 V100 的 EnvA 有三负载与 Galvatron 同吞吐、少搜索时间；两机 10Gbps 的 EnvB 上 BERT-Huge-32（mini-batch 16）作者报 5.29→8.97 samples/s，为第 10–60 步均值，非全训练墙钟，精度未绑定该表。Table 3 同一 solver 限制为 inter-only/intra-only，部分目标失去可行解，但 ViT/Swin 的 inter-only 已与联合方案同速；T5 消融 batch 与主表不同。Ch36 的并行维度组合及计划等价、运行结果双验已覆盖工程决策，此处保留作一份联合搜索对照。

### [Scaling Sentence Embeddings v1](https://arxiv.org/pdf/2307.16645v1)

§3 / §4 Tables 1–3 用句级输出约束的 PromptEOL 读取末位置隐藏向量，另比较 ICL 或对比微调。Table 1 无微调 ICL 的 OPT 13B / 66B 平均 STS Spearman ×100 为 79.04 / 78.19，66B 未用 ICL 则是 68.84；§4 的迁移任务反而受益于更大模型。不能把规模、示例、输出读出和监督一并改动后声称纯规模因果，也不证明检索召回或线上成本。Ch12「输出几何与目标对表示的约束」已有按读出和目标验收的原则；本组模型和 benchmark 只作具体例证。

### [Okapi v1](https://arxiv.org/pdf/2307.16039v1)

§2–3 以翻译的 Alpaca 指令 SFT、翻译回复并用 ChatGPT 做多语重排，再训分语种奖励模型及 PPO；“RLHF”在这里不能等同于各语种原生人工偏好。§4 Tables 3–6 基座内对比 SFT 与再加后训，多个翻译考试有局部改善；低资源语言不能用 LLaMA 缺测行外推，任务/语种并非每项提高。生成评价是翻译的 ARC/HellaSwag/MMLU，没有同等训练预算、原生语言偏好或公平性对照。Ch31 中评估数据与偏好来源须分别验证；该受限多语证据留报告，不据此规定上线预算。

### [AntGPT v1](https://arxiv.org/pdf/2307.16368v1)

§3–4 Tables 1–2 把视频识别后的动词/名词序列与目标推断拆开，分别比较下一动作预测和加推断/真值目标的分支。Ego4D v1 表 1 在相同 image features 上，加 ICL 推断目标将动词/名词编辑距离 0.735/0.753 降至 0.724/0.744，EK-55/Gaze 的 frequent 动作 mAP 却略降。元数据 oracle 是诊断上界，不是推理可用输入；识别错误会传入下游，视频动作标签准确率不等动作执行或闭环 world model。只留在 Ch25/26 边界的预测实例，不将任务动作标签当物理机制。

### [Algorithm Portfolio IRT v1](https://arxiv.org/pdf/2307.15850v1)

§3 把性能矩阵的连续 IRT 用于估计相对数据难度与各算法响应，§4.1–4.4 用难度轴平滑，示例 CSP-Minizinc 的曲线在难度区间有不同优势；§5 以 mean performance gap 比较十折选出的组合与其他组合。难度从同一算法池及其变换后的指标推断，换池/换指标需重拟，不能当独立真值或一般 LLM 能力量尺。Ch66 已要求冻结池/任务和留出验证；留作独立于平均排行的局部诊断实例。

### [Generative Modeling and Empirical Deviation v1](https://arxiv.org/pdf/2307.16422v1)

§2、§3 Theorem 1、§4 Theorem 2 分别定义近似左逆惩罚、到数据生成分布的 IPM 上界、到经验分布的下界。上界依赖 iid、Lipschitz 和 oracle 生成器近似假设；能取合适 Lipschitz 左逆时的上界才出现 (n^{-1/d}) 型潜维速率。离经验分布远不等于某训练样本不会被复制或满足差分隐私；弱惩罚的下界也有扣项。没有现成扩散模型、隐私攻击评估或部署质量对照。Ch24/Ch66 不改为通用防记忆规则。

### [Data Variability in Neural Network Bayesian Inference v1](https://arxiv.org/pdf/2307.16695v1)

§II–III 从无限宽 NNGP 的分块核统计出发，展开核项异质性对平均预测/学习曲线的扰动修正；对照是同设定只用块均值的近似，另用合成和有限 MNIST / Gaussianized MNIST 检验。核均值不能无条件吸收核条目方差或群体不均衡；这是 Bayesian kernel 情形，不是有限宽的特征学习、SGD 动力学或 LLM scaling 外推。Ch4 作为条件受限的解析支线保留在报告。

### [DNN Classification with Logistic Loss v1](https://arxiv.org/pdf/2307.16792v1)

§2 Theorems 2.1–2.4、2.6 用 oracle 不等式和 ReLU 对近零 log 的逼近控制无界 logistic 目标，另给 minimax 下界；iid 二分类有 Hölder 条件，只有条件类概率具有低元组合结构及正则性时才摆脱环境维数。比较的是统计收敛率，不是优化器、训练速度、多类生成或所有高维数据的保证。Ch4 已区分数据结构归纳偏置与规模；不将率界搬作大模型训练准则。

### [UnIVAL v1](https://arxiv.org/pdf/2307.16184v1)

§4 Tables 2–4 将不同模态编码接到共享 encoder-decoder；与按数据集大小供样相比，任务均衡比较显示加入大图文集不必等同所有目标改善。多阶段对照先图文再混合数据，报告的时间按 epoch、用相同卡数，不是等 token 或完整训练净时；跨任务数据混用也不是单组件证据。无音频预训而后做音频微调是迁移，不是零样本四模态训练。Ch23「多模态联合训练」「共享表示的收益来自可控的容量交换」已有同取舍，不另加配方。

### [VITS2 v1](https://arxiv.org/pdf/2307.16430v1)

§3–4 Tables 1/3/4 在 VITS 单阶段框架比较时长预测、对齐和 flow 的改动；无 duration 对抗项、无对齐噪声和无 Transformer 是分项消融。LJ Speech normalized-text / phoneme CER 为 4.01 / 3.92，VITS 两路差距更大；不能断言通用不需发音前处理。Table 4 仅 500 句 LJ、单 V100、batch 1 的波形生成；训练为四 V100 的每步耗时，不含生产音质或流式 SLO。Ch24 只保留该中间接口可简化的局部案例。

### [UniVTG v1](https://arxiv.org/pdf/2307.16715v1)

§3–4 将点、区间和曲线标注变为统一的前景、边界及显著性读出，可让原本不能互用的监督共同训练；§5 Tables 2/6/7 区分有无预训、标注转换及汇总质量，转换收益随 benchmark 而异（如曲线组合并非所有域胜出）。伪补标并不等真实时间边界；大数据预训比较不隔离等预算架构增量。Ch23 的时间身份与不同消费者约束已覆盖，留本日报。

### [Voxel-Point Progressive Representation v1](https://arxiv.org/pdf/2307.16605v1)

§2–3 先由规则 voxel 表示建立粗语义/几何，再在稀疏点接口补细节；Table 2 是 ShapeNetCore13 文字条件质量对照，Point-E 是外部训练后零样本，训练人口不等价。Table 1 的时间/能力汇总不能单独证明同硬件、同预算和同质量胜；点云细节也不代表有效 mesh、仿真或安全资产。Ch24 已有分阶段表示与消费者取舍，此处为历史一例。

### [Semi-Supervised Split Federated Learning v1](https://arxiv.org/pdf/2307.15870v1)

§III–V 将有标签的服务器训练与无标签客户端拆分，按两段 loss 变化调全局更新频率；Fig. 6–7 / Table III 的达到目标精度对照同时列计算和通信。SVHN 小模型上发送切分激活的代价会压过局部节省，部分基线达不到较高精度且不进入同精度比较。结论限作者非 IID 任务与网络配置，不能拿峰值加速比替代集中式大模型训练。Ch36 仅留通信/计算取舍实例。

### [Subspace Distillation v1](https://arxiv.org/pdf/2307.16419v1)

§3–5 Fig. 3、Table 1/4/5 用特征局部线性子空间约束替代逐样本 logit 等同，比较不同 replay 容量和子空间维数，普通缓冲条件下 DER 某些配置仍更好，组合又取得不同结果。子空间构造和保存有成本，class-incremental 与有 task ID 的 task-incremental 不是同一协议；分类/分割例不证 LLM 持续学习。Ch5 与 Ch27 不改为推荐默认配方。

### [Sampling to Distill v1](https://arxiv.org/pdf/2307.16601v1)

§3–4 以师模型筛选外部无标注语料并传递跨样本关系，替代每次专门生成原数据的替代品。按 [v1 原始 TeX](https://arxiv.org/src/2307.16601v1) 的 `arxiv_7_31.tex` 核对，Table 2 的 150K 和 600K 是 CIFAR-10/CIFAR-100 的两档采样预算；在每档各与同档 DFND 比较。ImageNet 是另列的 600K 设置，不能把 150K/600K 两档归给 ImageNet。外部池来源和可采覆盖、教师处理及本地筛选/清洗均需另计，不能从学生精度说无数据依赖或普遍省总成本。Ch27 已有数据、teacher 和过滤账目；仅留具体对照。

### [HAGRID v1](https://arxiv.org/pdf/2307.16883v1)

§3/4 Tables 2–3/Fig. 3 从英文 MIRACL、给定证据的 GPT-3.5 答案中独立标“回答是否有用”和“证据是否支持”，把引用数量与归因真实性分离；样本里更多引用并没有更可靠，相关性曲线不证明加引证会导致错误。人工成本、同生成器、英文已知证据、选择偏差均限制外推，不能据此判任意 RAG 引用。Ch76 已分检索、引用与支持，Ch66 已分评价对象；本批留数据原件。

### [Primitive Skill-Based Robot Learning (SEED) v1](https://arxiv.org/pdf/2307.15801v1)

§III–V 将反馈对象从动作执行结果移到可读的技能提案。§IV-B 的五项是两项仿真、三项实机，不是五项实机：Fig. 5 是仿真两任务的低层步；Fig. 6 只比较一项实机任务 Cooking-Hotdog 的首个子目标，按高层技能步计，不代表完整任务；Fig. 7 才是三项实机任务中 SEED 对 TAMER 的反馈负担对照，横轴是人工反馈次数，不是墙钟时间。预设技能、人给反馈与筛除坏提案不能单独拆成算法功劳，未认证无人执行、复杂环境安全或 VLA 通用性。Ch26 已有 proposal/controller/safety envelope 分界，不把该局部辅助流程写成安全保证。

### [Text Retrieval Defense v1](https://arxiv.org/html/2307.16816v1#S3.SS2)

只取 §3.2 的 Tables 2–3 防御证据。[§3.2.1](https://arxiv.org/html/2307.16816v1#S3.SS1) 的 Table 2 比较逐文档分类在训练与测试类别相同或测试类别未见的条件，同类的高检测准确率不能推广给未见类别。Table 3 在固定重排模型下另测整榜 MRR@10、正常文档保留及每查询误删相关文档数（#DR）。同一 RoBERTa 防御器在表中相同阈值行加入 query 后，文档分类可更好，但列表示例的相关文档误删更多、MRR@10 更低；逐文档正确率不能代替整榜的效用回归。结果只支持所测离线重排条件，不给部署阈值、跨检索器保证或攻击操作。Ch76「RAG 安全必须覆盖完整状态生命周期」已要求把排名与下游效果分开并测误拒和效用回归，保留为历史对照。

### [Low-Precision Adapters v1](https://arxiv.org/html/2307.16867v1)

§3 的量化索引加统计量是存储格式，推理前仍需重建权重。VTAB-1K Table 1 固定维数对照位宽，Table 2 固定目标存储预算，以更低位宽换更大 adapter 维数：所列 AdaptFormer 从 FP32/维数 1 的 75.29 到 1-bit/维数 32 的 76.97，LoRA 从 75.70 到 76.72，均为平均准确率。这里同时改位宽和维数，名义预算仍需计元数据，不能把收益归给降位本身，或声称训练显存、推理速度、文本任务同样获益。Ch30「训练 Rank、部署 Rank 与分配预算」已把最终产物与训练成本分开；本案留作视觉任务的固定预算对照，不改共享正文。

### [Codable Text Watermarking v1](https://arxiv.org/pdf/2307.15992v1)

§3–6 把“是否有标记”扩为有 payload 的归因，区分编码成功率、载荷率、解码成本、输出质量与鲁棒；相对扩展的随机分区基线，概率均衡的可用词集可以减小质量代价，但代理模型、有限比较与长度约束共同决定结果。Table 2 只绑定 200-token 和单 GPU 的编码/解码时间，不能签生产消费成本、身份真实性或法律归属。不转述规避流程。Ch72 现有统计水印与签名/授权的区别不变。

### [Private Watermark v1](https://arxiv.org/pdf/2307.16230v1)

§3–5 将标记生成与只给判定的验证接口作为独立角色，Table 1 在 GPT-2 / OPT 及 C4 等有限设定比较错误，Table 2 共享层消融反映工件兼容与错判的权衡。只能支持该打分条件下的标记识别，不授验证器普适保密、身份真实性或抗自适应访问保证；不转述绕过条件。Ch72 仅报告此受限验证接口，不改既有取证政策。

### [Virtual Prompt Injection v1](https://arxiv.org/html/2307.16888v1#S6)

仅审防御相关摘要和 §6：风险可在指令微调数据/产物链形成，不能只把检查点放在运行时输入。文中对比训练阶段数据筛选及运行时防御，训练数据筛选在部分条件缓解，仍有条件下不能恢复到干净训练基线；不以单一测试敏感性替代 provenance、独立的数据审计、隔离与结果复验。无攻击构造、触发样例或操作细节。Ch72「从数据批准到产物发布」与「模型内部路由、训练数据与 Weight Repair 都进入攻击面」已覆盖边界。

### [L-Eval v2](https://arxiv.org/pdf/2307.11088v2)

[v1](https://arxiv.org/pdf/2307.11088v1) Table 3 已有检索、长度偏置和两种 judge；v2 §6.1/Table 3 补了同 4K 输入配额的对照。相对完整 Turbo-16K，GPT-4 judge 的表列胜率按顺序为：无检索截断 **39.83%**、BM25 **42.36%**、Ada **46.84%**。不同评估器的样本规模不同，不跨 judge 合并。同配额不等端到端代价相同，亦不证明检索总能替换全长。保留为 Ch75/76 的受限验收例，不改正文。

### [What Matters in Training a GPT4-Style Language Model v2](https://arxiv.org/pdf/2307.02469v2)

确版 [v1](https://export.arxiv.org/pdf/2307.02469v1) 和 v2 的主要训练消融题材仍旧；子版 Table 7 中同一 Lynx 的 Position 从 45.00 到 90.00，Perception 从 68.66 到 1373.23，Table 8 对应排名均未动，主文删去归一到 0–100 的说明。可确认两版计分口径不能直比，不能只从这两项数反推完整官方换算或新能力；二者仅作为评估更正送审。Ch66 不引用 “翻倍/二十倍” 作为性能提升。

### [NVCiM Tail Performance v1](https://arxiv.org/pdf/2307.15853v1)

§III–IV / Figs. 4–7：不是以平均分类精度替代设备尾部，而是在训练扰动选择中使用低百分位精度；以普通噪声及手选/搜索扰动对照。VGG-8 和 ResNet-18 的 CIFAR-10 试验用 6-bit 权重配置，使用 10,000 次电路/器件变化模拟，对 FeFET 是基于测量的设备模型而非量产实装验收。百分位受假设分布与数据集约束，不是物理下界或安全保证。Ch49 不据此推生产硬件或模型通用门槛。

### [Numerical Instability in 16-bit Training v1](https://arxiv.org/pdf/2307.16189v1)

§III–V / Table I 固定小模型，比较 Adam/RMSProp 在不同 epsilon 与数值保护下的稳定区间；低精度分母保护的开关能使某些配置避免接近随机猜测。数据是 MNIST、小型网络、单 RTX 3080；未给大模型 mixed-precision optimizer state、全规模端到端对照，既不定 universal epsilon 也不把低精度一刀切作结论。Ch28 仅作分母与状态精度需要单测的历史例证。

### [Part-Level Scene Reconstruction v1](https://arxiv.org/pdf/2307.16420v1)

§III–IV / Tables I–II 将物体级 CAD 替换改成部件重组，并分别估计连接/关节关系；与 whole-object baseline 比几何拟合，另评估关节父子关系和类型。这是从观测产出可操作结构的替代接口，而不是像素相似即有动力学。真实扫描和静态重建不等经过真实闭环验证，作者也列出语义分割误传与关节推断失败。Ch25/26 只留几何代理与真实环境分离的比较。

### [TTS Flow / Diffusion v1](https://arxiv.org/pdf/2307.16679v1)

§3–5 Tables 2–5 将声学模型固定 oracle 韵律输入的比较与韵律模型单独/全链评价分离。声学端在所测听评偏向 Flow-AM，韵律生成端 Flow-PM 与 Diff-PM 均能减少 L2 平均化，某些客观差异不转为听者偏好。设定只支持各中间目标/听评分别验收；不得推出 flow 普遍优于 diffusion，或 oracle 韵律可在线获得。Ch24 已区分生成接口和评价，保留局部比较。

### [LP-MusicCaps v1](https://arxiv.org/pdf/2307.16372v1)

§3/5 Tables 2/4：把音频的原始标签改写成配对伪说明，原文同时做了同架构/同音频量的替代伪标对照和有监督目标域适配。迁移微调的多项指标更好不等无标零样本也普遍更好，正文明确后者多数指标不及有监督基线；词语多样性也不认证新增描述真的可从音频听出。新增的是跨模态监督生成的有限比较，不依伪说明数量批准覆盖；Ch27 只留报告。

### [SelfSeg v1](https://arxiv.org/pdf/2307.16400v1)

§3–5：把分词学习放到单语词典和被遮蔽字符上，而非在平行语料上训练；动态规划选切分、训练可用随机备选切分。实验同词表设置比较 BPE、SentencePiece、BPE-dropout 与若干神经/统计切分；ALT 中低资源翻译证据和高资源强基线分开。翻译依然需要平行语料，分词优化不等生成模型无需跨语监督，也未验 LLM 上的繁体/脚本覆盖、往返保真和服务吞吐。Ch11 不凭 NMT 分数更改默认 tokenizer。

### [Non-Rigid Grasp-Pose Registration v1](https://arxiv.org/pdf/2307.16499v1)

§III–V / Table II 与策略对照：从同类物体的一份示范迁移几何姿态，再把该姿态作为策略优化的引导，不是把源轨迹原样回放。任务空间姿态误差和后续成功需分开验；同类别、部分点云、仿真任务与高额模拟步数约束所谓零样本，不证跨类别实机或动作安全。Ch26 仅记录工具几何接口与控制策略的分工。

### [Learning Whom to Trust in Navigation v1](https://arxiv.org/pdf/2307.16710v1)

§III–V / Tables II–IV：让高层学习在两个低层规划器间选择，而非最初就将两个策略揉成一个。仿真分噪声与地图条件；12 次实机试验中，混合方案与单独神经方案都达到同成功率，路径效率有别。不能以成功子集的 SPL 代替全样本成功率，也不能以仿真训练和小样本室内实机签现场安全。Ch26 仅作复用已有规划器的局部证据。

## Curie 定点补检证据

### [DiffProsody v1](https://arxiv.org/pdf/2307.16549v1)

§III 将词级潜韵律生成、mel 解码和 HiFi-GAN 波形合成拆开，另用韵律条件判别器给 TTS 训练约束；判别器不是多一个在线去噪步骤。英语多说话人 VCTK 上，[§IV-G/H、Fig. 6、Tables III–IV](https://arxiv.org/pdf/2307.16549v1#page=9) 给出两条不同对照：DDGAN 四步与 DDPM 百步的表列 RTF 为 0.054 与 0.871，§IV-G 用它们比较韵律生成，不据此声称包含文本前端、解码、vocoder 与排队的服务加速。二者 WER 为 2.55% 与 2.76%，但 DDPM 的时长误差与说话人 EER 略低，不能说各轴质量相同或全面领先。移去韵律条件判别器，表列 RTF 同为 0.054，但 WER 升到 3.39%，配对 CMOS 相对完整模型为 -0.171。单独改变训练组件与改写采样器是两个决策；批量、并发及服务 SLO 未报告，未复现实验。

Books **仅报告**：Ch24「并行与少步生成必须声明依赖、轨迹和状态边界」已要求分算局部步数、后续消费者与全链验收；本案只补充语音的 VCTK 消融证据，不证明通用少步配方或韵律变量已完全解耦。#518 对比的是给定/预测韵律及声学阶段的 flow 与 diffusion，不与此处的 DDGAN 步数或判别器对照合并。

### [Lookbehind v1](https://arxiv.org/pdf/2307.16704v1)

[§2.2–2.3、Fig. 2–3](https://arxiv.org/pdf/2307.16704v1#page=4)：Lookahead 在每个内步重新取 minibatch 并做一次普通 SAM 更新；Lookbehind 在一次外步内固定 minibatch，沿同一扰动轨迹累进，用各内步的受扰梯度累积下降方向，再把这次结果插值提交给慢权重。两者不是把同样的内循环改名。§3.1 Fig. 4 在等内步数比较 CIFAR-10/100 的 ResNet，作者报告 Lookbehind 的有限准确率优势；§3.4 Figs. 1/7 另报告训练损失与局部 m-sharpness，Fig. 7 按最高量测半径的 sharpness 选插值系数，不能外推为全部半径/结果均优。§4.1 Table 1 与 Appendix A.1 是固定 epoch、batch 制度；内步数相同不使梯度求值、每次见到的样本或墙钟相同，未看到 v1 为该结论提供严格等反传预算对照。本次不采用等成本收益、全模型收敛或量化部署鲁棒性；未核实现、未复现。

Books **仅报告**：Ch28「更新方向、谱正则与局部下降不是同一目标」已将邻域试探、提交更新与完整梯度费用分开。此处保留多点下降与末点下降的历史替代设计，但现有视觉对照不改变等预算选型，不在共享正文增加推荐。

### [Text-CRS v1](https://arxiv.org/html/2307.16630v1#S6)

只取防御证据。§IV/V-B 的随机平滑为受测分类器在声明的词级变化集合、位置与嵌入度量及统计置信条件内给标签不变证书；半径不是可跨变换或跨模型互换的编辑次数，也不认证语义正确、生成安全或工具执行。§VI-A/B 在 AG News、Amazon、IMDB 上测 LSTM/BERT；认证准确率的分子是分类正确且通过证书，不是所有预测中的认证覆盖率。Table VI 与 Table IX 分开读：例如 AG/LSTM 插入列在两档所测噪声下，认证准确率的表列值为 88.6% 与 82.8%，同列正常样本准确率为 90.38% 与 84.83%，未做鲁棒训练的正常准确率是 91.79%。Figs. 6–9 显示更宽半径边界会牺牲认证比例，Fig. 11 显示更紧统计估计另付重复求值；不把按配置取最优的均值当固定部署点，不混用 Table VII 的经验准确率与认证准确率。未采攻击样例、操作细节或未验证的服务成本。

Books **仅报告**：Ch72 的安全验收不把局部输入邻域的固定标签保证扩大到任意文本或真实输出效果。这里留分类证书、覆盖、正常效用和认证成本的有限实证，不把该证书变成开放式 LLM/Agent 的发布门槛。
