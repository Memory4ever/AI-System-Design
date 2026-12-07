# 2025-03-01 Daily：arXiv B 批同轨查漏（作者）

**窗口：** 2025-02-28 BJT。**检查时间：** 2026-12-02 09:45 起（BJT）。这是作者补充材料，不是独立复核或日报验收。

复用 [B 作者稿](./ARXIV_AUTHOR_B.md) 和 [独立回执](./INDEPENDENT.md) 的既有判断，不重审、不改判。指定六项只从 `/tmp/asd-20250228-cs-identity.json` 定点读取榜位、ID、标题、类别与完整摘要；补漏仅在同榜 B 段做标题级定向匹配（图文指令筛选、生成控制与蒸馏、知识编辑/遗忘、组合视觉评价；另用模型与系统主题词对照已记条目），逐条对照同日已有作者稿与独立回执。只新增实读 #240、#323 的题摘；没有把 #175–335 变成逐条队列，也不由未读条目推断覆盖完毕。

八项均为 [归档的 arXiv CS 官方原榜](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new) 的 New；按[已核公告上下界](./INDEPENDENT.md#公告日期与原页恢复)，本批计划公告下界 02-28 09:00 BJT、原榜已可见上界 02-28 21:30:38 BJT，故 arXiv v1 公开事件归 2025-02-28 BJT，不以 02-27 提交日期当发布日期。当前官方记录仅用于核对身份、版本和撤回/修订提示，未见撤回；未通读各版本，必要证据均固定 v1。以下分数顺序为 Design Delta + System Reach + Durability。

## 指定六项

### New #234 · [ViSA · 2502.19917v1](https://arxiv.org/html/2502.19917v1) · Zhenyu Liu 等 · cs.CL

**题摘与核对：** *Picking the Cream of the Crop: Visual-Centric Data Selection with Collaborative Agents*。摘要针对图片信息不足及图文指令错配，提出先看视觉信息，再看指令质量与图文关联。v1 §3.1–3.4 确认不是把新生成的指令批量加入，而是在原有指令池上分开筛两类信号；§3.4 的这个流程从 175K 抽样池到约 100K 图像筛选结果，再到 80K 指令，摘要的 2.5% 不是 80K/175K，也不是训练 token 或总成本比。

**拟入选，2+2+2=6，标准证据。** v1 §§4.3–5、Tables 1–2：Qwen2-VL-2B 完整筛选 80K 的 TextVQA 81.4，去指令质量筛选的 100K 臂 75.8；只支持受测流程中多保留样本未补回配对质量，非等样本/等 token 消融。7B 相对原模型的 OKVQA 58.0→54.2 是反侧，不把 72B LoRA 和小模型全参结果合并。筛选模型打分及训练净成本未获等预算验证。**Books：仅报告**（`TRAIN-DATA`，Ch27）；留作分别验图像信息与配对相关性的例证，不以固定 80K 或本文阈值替代通用数据配方，也不是 Agent 协作架构证据。

### New #241 · [IDS · 2502.19930v1](https://arxiv.org/html/2502.19930v1) · SeonHwa Kim 等 · cs.CV

**题摘与核对：** *Identity-preserving Distillation Sampling by Fixed-Point Iterator*。普通 SDS/DDS 借参考对减偏后仍可能把源物体构形一并改掉；v1 §4 的固定点正则在编辑优化内先把源侧去噪预测拉回原源潜变量，再复用校正噪声引导编辑梯度。改变的是源侧分数约束及编辑时计算，不是重训生成骨干或只把现成采样器接到新任务。

**拟入选，2+1+2=5，标准证据。** v1 §5.1/Table 1、§6.1、§7/Table 4、App. C：Stable Diffusion v1.4、单 RTX 3090 的 InstructPix2Pix 上，IDS vs CDS 背景 PSNR 29.25 vs 27.35、LPIPS 0.19 vs 0.21，但目标文本 CLIP 0.28 vs 0.29。源保持与目标符合须分看；不采用 Table 1 与 App. D 文字方向不一致的 IoU 表述。代价是编辑环内额外的源侧迭代，未获等时间收益、一般收敛证书或目标侧保真保证。**Books：仅报告**（`MULTIMODAL-GENERATIVE-PARADIGMS`，Ch24）；这是 score distillation 编辑的局部取舍，不改通用去噪或世界状态合同。

### New #252 · [GeoEdit · 2502.19953v1](https://arxiv.org/html/2502.19953v1) · Yujie Feng 等 · cs.CL

**题摘与核对：** *GeoEdit: Geometric Knowledge Editing for Large Language Models*。摘要用旧/新知识的微调增量方向来区分可融合、冲突与不更新的位置。v1 §4–5 确认按神经元比较经自编码器压缩的任务向量，近正交遮罩，其余按方向和重要性融合；需要能构造旧/新任务向量，不能从角度标签证明神经元储存某个事实。

**拟入选，2+2+2=6，标准证据。** v1 Tables 1–2：LLaMA2-7B/ZsRE 全参 GeoEdit 的编辑命中/泛化/局部性 85.21/82.43/75.71；移除近正交遮罩、换为保留新知识微调增量后为 85.29/82.86/71.70，说明保邻域不是同时最大化编辑命中。主对照先用显式旧知识构造原模型，评价还包含 CounterFact；额外微调与向量压缩要付费，未获等算力、连续编辑后完整历史或真实数据删除保证。**Books：仅报告**（`TRAIN-SFT`，Ch29）；参数更新前可单独校验编辑和局部性，但不给通用角度阈值，不与 #216 的多模态评测重复计为同一增量。

### New #260 · [Deterministic or probabilistic? · 2502.19965v1](https://arxiv.org/html/2502.19965v1) · Javier Coronado-Blázquez · cs.CL / cs.AI

**题摘与核对：** *The psychology of LLMs as random number generators*。摘要考察模型、提示语言、温度和取值范围对生成数字的偏好。v1 §§2–3/Table 1、Fig. 9 的 Python `randint` 对照是在**最终数值字符串**上比较分布；例如 1–100 的部分低温 API 组高度集中，但并非所有模型升温后都同向变化。不存在冻结 logits、后处理和随机数消费的 sampler 对照；语言相关性也不识别训练语料的因果。**排除，不评分**：是把现有生成器当均匀 RNG 的任务性测量，不改变 [Ch20 的条件 token 采样与序列级分布分账](../../../../../books/part-02-model/20-sampling.md#局部校准误差会复合成序列级多样性坍缩)，不把抽样偏态解释为内部 RNG 损坏。

### New #263 · [Can Large Language Models Unveil the Mysteries? · 2502.19973v1](https://arxiv.org/html/2502.19973v1) · Chao Wang 等 · cs.CV / cs.AI

**题摘与核对：** *An Exploration of Their Ability to Unlock Information in Complex Scenarios*。摘要用多图组合线索构造 CVQA 和 CPVQA，并比较文字化推理、解码和语义检索。v1 §3 确认是 36 个游戏场景来源的离线谜题，不是真实权限或认证评测；§5/Table 1 在良性 CVQA 上，固定 ChatGPT-4o 换 Qwen-VL 与 LLaVA-1.6-7B 字幕后总体分为 33.04 和 29.52。该比较同时暴露上游可见信息的依赖，未隔离单项感知和跨线索组合，也不从摘要的跨系统提升认定解码或检索的独立增益。**排除，不评分**：只支持这批游戏题的端到端诊断，不足以改变多模态组合推理的评价或系统选型；不采用 CPVQA 解题流程、样例或操作。

### New #269 · [UGBench / PerMU · 2502.19982v1](https://arxiv.org/html/2502.19982v1) · Huazheng Wang 等 · cs.CL / cs.LG

**题摘与核对：** 当日题名 *Erasing Without Remembering: Safeguarding Knowledge Forgetting in Large Language Models*；摘要将原样本遗忘与改写/关联知识上的遗忘分开，并提出基于扰动的防御性训练。已核 [当前身份](https://arxiv.org/abs/2502.19982) 改为 *Implicit Knowledge Forgetting*，摘要范围也变化；只采用 New 榜与 v1，不移用后来版本的基准、模型或数字。

**拟入选，2+2+2=6，标准证据（只限防御）。** v1 §§III-A/B、IV、VI-B，Table IV 的 LLaMA2-7B / 合成身份 TOFU Rephrased Forget05：PerMU 的 Forget Probability 30.14、Model Utility 61.21，WHP 对应 53.37/60.73；只用保留集重训的 Retain 对照对应 12.29/59.30。本项增量是把改写人口的残余匹配与保留效用单独验收，不能把低改写概率、原题失配或作者报告的相对改善当删除证明。训练、留出样本和比较重训基线均有成本；合成人口不支持生产、法律或合规保证。**Books：仅报告**（`PLATFORM-SECURITY`，Ch72）；不据这组代理指标改生产删除验收，不记录样本模板、提取过程、扰动实现或运行参数，不访问代码或复现。

## 同轨明显遗漏

### New #240 · [DiffCSS · 2502.19924v1](https://arxiv.org/html/2502.19924v1) · Weihao Wu 等 · cs.SD / cs.AI / eess.AS

**题摘与核对：** *Diverse and Expressive Conversational Speech Synthesis with Diffusion Models*。摘要将确定性的韵律预测改为对话条件分布采样，再用语言模型式 TTS 合成；v1 §II-A–C 确认扩散发生在固定长度韵律表示，使用历史文本/韵律与当前文本作为条件，而声学 token 仍由冻结的自回归 TTS 骨干生成。和 #241 同是控制信号引入生成的设计，但非同一机制。arXiv 摘要页的 ICASSP 录用标签和[作者演示页](https://w-w-h.github.io/DiffCSS/)的投稿题头不提供更早完整正文的公开日期。

**拟入选，2+2+2=6，标准证据。** v1 §III-B–E / Tables I–II：DailyTalk 同构 Transformer 预测臂不做扩散，20 个韵律簇的聚合 JSD 为 0.181，对扩散臂 0.036；15 样本、20 听者下连贯度 MOS 为 3.253 vs 3.574。去历史声学上下文单独训练后 JSD 回到 0.129；聚合分布接近不是同一对话下的多样性已经校准。多步去噪与随后声学解码都收费，流式首包、实时率和等计算泛化未核。**Books：仅报告**（`MULTIMODAL-GENERATIVE-PARADIGMS`，Ch24）；只例证随机性落在中间控制信号而非替换 AR 骨干，不改变普遍音频部署取舍。

### New #323 · [Specialist–MLLM REC 扩展 · 2502.20104v1](https://arxiv.org/html/2502.20104v1) · Xuzheng Yang 等 · cs.CV

**题摘与核对：** *New Dataset and Methods for Fine-Grained Compositional Referring Expression Comprehension via Specialist-MLLM Collaboration*。摘要有难度/负例、任务路由和候选区域选择两层。[EMNLP 2024 原件](https://aclanthology.org/2024.emnlp-main.864/)已公开同一 FineCops-Ref 难度和负例设计，不把旧数据集重记为首发；只取当日扩展稿 v1 §IV–V 新增的候选区域选择（CRS）及其反侧，不引入后续版。

**拟入选，2+2+2=6，标准证据。** CRS 将候选框生成交给检测模型，MLLM 选择候选或「无」，改变自由生成坐标的接口，也引入候选召回上限。v1 Table VIII 的 Qwen2-VL-7B，原提示微调 vs CRS 微调的正例定位准确 64.45→79.00，但负例正确选「无」62.31→27.08；表中匹配对 Recall@1 另计，不能替负例正确率。Table XI 同族不同候选数也非单调；检测、候选预处理及额外微调要付费，不能证明所有模型同时提高定位和拒错、或部署时延更好。**Books：仅报告**（`PLATFORM-EVALUATION-SYSTEM`，Ch66）；只取同一候选化改动可使两种任务指标反向的证据，不采默认候选数或通用路由结论。

## 停止点

本波共 8 项实际判断（指定 6 项、同轨补漏 2 项）：6 项拟入选并完成作者标准证据、2 项排除。拟入选项及相关反侧待非作者独立复核，本轮不代签，也不据此重开已有 B 结果或继续扩池。未读全文、运行代码、复现或采纳任何安全操作；未使用 Catchup、未检查混元、未写日报、Books、State、其他日期或 Git。
