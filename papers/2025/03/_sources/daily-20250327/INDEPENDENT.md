# 03/27 首批非作者校准

复核者：Mencius（Codex，本日非作者）。范围仅北京时间 2025-03-26（UTC `[03-25 16:00,03-26 16:00)`）的[首批和具名机构线索](DISCOVERY.md)。实解 [CS 原榜](https://web.archive.org/web/20250326124517id_/https://arxiv.org/list/cs/new)，2,674,115 B、SHA-256 `0ef2440cad427436ee9d0e53d19f017e776e2e125a58b02d76da40794898bc64`；页头 Wednesday, 26 March 2025，440 New、53 Cross、394 Replacement，六个 New 和三个 Replacement 原位一致。按当期日程，纽约周二 20:00 EDT = 北京周三 08:00；原榜证公告，不把提交时刻、页抓取或旧会议列名当首公开。只读具名题摘并定点查必要原件，不全扫原榜、不作全日覆盖签字。

## 六项首批准入

| 原榜／精确原件 | 非作者判断 |
| --- | --- |
| New #47 [Mist v1](https://arxiv.org/abs/2503.19050v1) | **准入 3+2+2=7，深入。** 按阶段分别解 PP stage 间带微批不均衡与重叠的 MILP、stage 内存/时间双目标配置，以抽样 Pareto 候选连接并用符号模型减搜索代价；不能把两个模型内层最优拼作实际执行的全局最优或把不同基线峰值相乘。[EuroSys 录用页](https://2025.eurosys.org/accepted-papers.html)只证同作者/身份；[ACM DOI 登记](https://api.crossref.org/works/10.1145/3689031.3717461)的正式在线/印刷日为 03-30，`created=03-26T06:25:20Z` 不是早稿。作者仓 02-06 的创建字段也不证当时公开同核正文；公开 releases 列表无条目。当前没有定日早稿推翻 03-26 原榜。正式只查符号估计、使用的 overlap/不均衡条件和实际硬件对照。 |
| New #111 [Overtrained Language Models v1](https://arxiv.org/html/2503.19206v1) | **准入 3+2+3=8，深入。** 基座随 token 改善却可能在修改后反退；§§2–3 的实际轨迹应分固定与调优学习率、基座与后训练、直接高斯扰动与实际 SFT，§4 的理论不授一般优化器或阈值。受测 OLMo-1B 3T 与 2.3T 不是任意模型训练上限。SCOPE 录用只能领到同名稿，具名 OpenReview forum 返回验证页，未绕过；未见窗前可定日的正式正文，不能拿后出的 PMLR 或 v2 回填。 |
| New #344 [AdaptiVocab v1](https://arxiv.org/abs/2503.19693v1) | **准入 2+2+2=6，标准。** 用领域 n-gram 换出现有词并用既有 embedding 加权初始化，少量微调后用更短 token 序列换特定领域效率；并非减词表容量、运行中自由改 ID 或单 token 更快。正式用精确 PDF，查 tokenizer/输入输出表联动、替换与初始化开关、两组 7B 与目标域/域外质量，把长度、实际时延及部署兼容性分账。 |
| New #371 [Dita v1](https://arxiv.org/html/2503.19757v1) | **旧机制去重；新版候选暂保留，不先计入。** 同首作者组 [2410.15959v1 §3.1、§4.4](https://arxiv.org/html/2410.15959v1#S3.SS1) 已以 causal Transformer in-context 去噪连续 action chunks、DINOv2/Q-Former/FiLM 和单第三视角，并有 Franka 的 zero/10-shot，且 [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2410.15959) `registered=2024-10-22T04:05:33Z`。改名和这些机制不新。可准入的窄差额是新版 §5 及附录 C 对更长/更复杂动作、两阶段成功及 LoRA 与全量适配失败边界的直接证据；老版主要是放置位置变化下的单步抓取。差额若证在本窗，可按原 2+2+2=6 的标准投入，只审新增验证。日期夹界见下。 |
| New #429 [TokenHSI v1](https://arxiv.org/html/2503.19901v1#S3) | **准入 2+2+2=6，标准。** 共享本体 token、可变任务 token 和 mask 让基础技能及新增任务接口复用统一策略；不是用语言标签调用多个独立控制器。§3.4、§4.2 先查新增 tokenizer 与适配训练成本、任务条件/控制权和组合失效；模拟物理约束不等真实机体或任意技能可组合。 |
| New #431 [PS3 v1](https://arxiv.org/abs/2503.19903v1) | **准入 3+2+2=7，深入。** 把选择放在高分辨率视觉编码前，训练施加区域与详细局部 caption 的对齐，用低分辨率全局和局部选择做双路；与先全图编码再裁 LM token 不同。正式对齐 patch 数、区域选择查询/编码实付、训练 caption 与 4KPro 标签的生成流程、基线同输入与图块预算；局部成本并非“4K 免费”。 |

**Dita 日期保留的精确边界。** [项目早期原回放](https://web.archive.org/web/20250326023744id_/https://robodita.github.io/)实取 49,007 B、SHA-256 `99763ed3879552db00e790287f78ab8e4c2ef7d9c850ff5e005102ec3d7c7d58`，题名、10-shot 长任务、Franka 演示及 `dita.pdf`/同 arXiv 链接已在北京 03-26 10:37:44 这份真实项目页中。它提供本窗上界，不排除更早发布。[公开 Pages 部署列表](https://api.github.com/repos/RoboDita/RoboDita.github.io/deployments?per_page=20)有 ID `2332595315`（03-25 10:03:41Z，北京 18:03:41）及更早记录；这是创建字段，未核到当时成功状态和锁定页面内容，不能断言 §5 已公开。该 API 后续实返公开配额 403，未重试。建议仅找 03-25 及此前该部署实际公开的固定页面/链接正文，或同期可定日官方制品验证是否已含新版实验；没有这层证据不要把旧机制记为本窗新，也不要拿当前项目页给旧部署贴内容。

项目 PDF 也只定位到[北京 03-26 10:41:10 的近窗回放](https://web.archive.org/web/20250326024110id_/https://robodita.github.io/dita.pdf)，实际响应 503，未把可用性索引当 PDF；arXiv v1 PDF 实收 6,111,297 B。没有可比的窗前 PDF 字节，仍按上述单点保留。

## 三项精确 Replacement

- **#752 CalibQuant：重要修订，通过差额校准；深入，不重复评分。** [v1 §3.3](https://arxiv.org/html/2502.14882v1#S3.SS3)不是无 1-bit 或无细粒度：已有 head 等分组、分位数取范围与显式反量化。[v2 §§4.1–4.3](https://arxiv.org/html/2502.14882v2#S4)改 K/V 逐 channel 范围，Eq. 6 把 key 反量化的 scale/bias 重排到 query 侧（对同一已量化 K 的代数等价，不等原浮点 K）；Eqs. 7–8 另做 softmax 前 score 校准，和 packing/Triton fusion 不能混为一种近似。定点保 §5.5/Table 4：固定 1-bit，校准与无校准 CIDEr 1.231／1.194；逐通道与去逐通道不是每项都同向，后者 SPICE 0.235 高于 0.231。§5.4/Fig. 3 的近 11× 是同显存上限各自最大 batch 的 decode 吞吐，不是等 batch kernel 倍数或 E2E 延迟。正式应另查校准是否作用于整行/视觉部分（共同平移对完整一行 softmax 抵消），并分清 text/visual、packing 元数据与质量反侧。
- **#795 CacheOPT：无实质差额，关闭本次版本。** 读取 [v1](https://arxiv.org/html/2503.13773v1) 与 [v2](https://arxiv.org/html/2503.13773v2)，主方法、公式/算法、评价段及表图题注未见会改判断的变化；规范化抽取的 203 个段落、标题、公式附属文本、表行/图注全序列相同。长度预测、KV 借用/预留、换出域、恢复选择与尾时延/SLO 结果均延续原机制；保留原归属，不把 PDF/HTML 版本增长当新机制，未审图资产逐像素。
- **#800 Expert Race：评价设置澄清，关闭本次版本。** [v1 §7.8](https://arxiv.org/html/2503.16057v1#S7.SS8)已有 ImageNet 256²、Fig. 11/§13 与 Table 7，以及 Fig. 11 样图 CFG 4；[v2 §7.8](https://arxiv.org/html/2503.16057v2#S7.SS8)新增一句把指标的 CFG 1.5 与样图 CFG 4.0 分开。204 个提取段/标题/表行/图注只有该段文字不同，原路由、正则、训练批与表指标没有可见新差额。保协议澄清，不作为新对照或重要修订；未审后发 v3。

## Gemini 与代表排除

- **Gemini 2.5 Pro Experimental：本窗官方发布，暂不作技术正面候选。** 实读[原公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)原 HTML 的 `datePublished=2025-03-25T17:00:00+00:00` → 北京 **03-26 01:00**，日级标题 03-25 和 03-28 修改字段不是矛盾，也不证明当前每句等同首稿。[官方 Gemini API 变更日志](https://ai.google.dev/gemini-api/docs/changelog#03-25-2025)交叉确认 `gemini-2.5-pro-exp-03-25` 为公开 experimental、thinking 默认开；首宣是 1M 上下文、2M 尚未交付，AI Studio 与当时有资格的 Gemini App 可用，Vertex AI 当时尚未发布。04-04 计费 public preview 是另一事件。Google [03-13 Flash Thinking 原公告](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/)已给 Advanced 1M 与文件上传，[02-05 原公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)已给 2.0 系列既有原生多模态/长上下文。保 2.5 Pro 新端点与限制的发布事实；不能称首次结合推理与 1M 或由榜分证明架构/计算控制新机制，不把后到 model card、GA 或价格倒灌。
- **#12／#57／#217：维持三类排除。** 分别实读原榜完整题摘。#12 [规划模型综述](https://arxiv.org/abs/2503.18971v1)梳理将 LLM 用作规划模型构建者的研究，没有新执行或保证；#57 [PDE 基础模型](https://arxiv.org/abs/2503.19081v1)以物理残差支撑科学求解器跨 PDE 泛化，落项目当前暂缓的 AI for Science；#217 [M²CD](https://arxiv.org/abs/2503.19406v1)有光学→SAR 对齐、MoE 与自蒸馏设计，但证据只改变专门遥感检测设置，未证跨模态基础模型或共享训练设施的通用差额。排除理由不互相替代，不外推未抽检材料。
- **#26 SRMIR：防御对照定点关闭，不评分。** [精确 v1 §§3.3、4／Table 1](https://arxiv.org/html/2503.18991v1#S4)摘要声称按类别训练/选择的方案更好但更贵，实际 §4.2 只把**线性合并**的 SRMIR 与三种基线比较；没有同预算的两种策略对照、跨域安全或正常任务代价。可报告作者设置中的有限防御结果作为筛选依据，不采用更强的分类策略、因果或安全保证，不记录诱导步骤、材料或实现。后版不是本窗证据。
- **OpenAI Security on the Path to AGI：维持技术排除。** 官方 RSS 的 03-26 10:00Z 为北京 18:00；[原公告](https://openai.com/index/security-on-the-path-to-agi/)确有赏金、资助、披露合作和防御部署描述，而不是一篇已给失效条件/独立对照的模型、隔离或检测机制技术报告。保治理观察，不将合作或赏金变化写作系统机制或能力验证；未追攻击细节。

本回执只签限定范围的准入与订正；五项首批 v1 可推进评审、Dita 保留同家族的差额日期、CalibQuant 按重要修订推进；其余具名结果不扩大原作者工作。未改日报、发现记录、Books、State 或 Git 索引；不签正式全文、Books 或整日，未启动 03/29。

## 六项正式证据与 Books 差额

复核者：Mencius（Codex，本日非作者）。独立读[作者正式稿](EVIDENCE.md)、对应精确版本的必要机制/表图与下列 Books 现文。沿用前次日期和评分；Dita 的新版差额日期仍保留，本批未重新处理。

- **Mist v1：7 分，深入通过／仅报告。** [§§4–6](https://arxiv.org/html/2503.19050v1#S5)以模型、global batch 和可用 mesh 为输入，各 stage 的设备分配仍是求解变量；stage 内用稳定微批时间与首尾额外开销的 Pareto 候选，stage 间用 MILP 排层/设备/重算，不能写成 stage 内存/时间的任意全局最优。§5.2 的 GPU compute/NCCL/H2D/D2H 共享资源要计降速。Tables 3–4/Figs. 11–12 确认 L4 24GB/2K/无 NVLink/100Gbps 与 A100 40GB/4K/有 NVLink/400Gbps 的两路；Aceso 对照在**未启用 FlashAttention**的 Fig. 12，不能混入 Fig. 11，且 GPT-3 13B/16 A100 一点近似持平。较大的 LLaMA 收益含 RMSNorm/RoPE kernel 差异；§6.6 的 runtime 误差先平移均值并漏 optimizer step 等部分费用，仅支持候选相对估计。实读 `TRAIN-DISTRIBUTED-TRAINING` Ch36 §「从手写 Plan 到可校准的并行规划器」（1724 起）及 Ch38 stage–mesh/依赖调度相邻段，现文已把 profiling/预测、互扰与真实 step 验收分开，也已有 stage 资源/不平衡权衡；本系统的特定分解与混合测量留报。
- **Overtrained Language Models v1：8 分，深入通过；仅建议 Ch28 窄证据补强，非 PRE。** [§2/Fig. 2、§§3.2/3.4.2/Fig. 6、附录 B/C](https://arxiv.org/html/2503.19206v1#S2)确认 OLMo-1B 图为三次独立微调、每检查点按任务 ID 验证调 LR，2.353T/3.094T 是附录的 revision token 数，不是通用阈值；Anthropic-HH 有 ID/OOD 反退，LLaVA 切片的特定 OOD 退步与基座差距不能混为同一读数。该实用对照的检查点来自同一条 annealing 轨迹。**作者稿“同时停止”请改为“不同长度从零各训，在各自预算终点 cosine 衰减到零”**；§3.2 的控制只消除最终 LR 不等，非同一步停止或整条 schedule 相同。Fig. 6 的 30M 小模型即使按 ID 选择 LR，仍有任务呈 ID 或 C4 PPL 退化，非全任务必跌；C4 PPL 是 retention proxy，减小更新可能保留旧能力却牺牲 ID；§4 线性/Gaussian 构造与直接注噪不充当真实 SFT 统一解释。实读 `TRAIN-PRETRAINING` Ch28 §「Learning-rate schedule 为什么决定训练轨迹」1549–1551 及后接 weight decay：已写 base checkpoint × SFT update scale、任务拟合/held-out retention 与 cooldown 相关非因果。若拟文只重述联合验收，应判已有覆盖。唯一值得在 1551 后、weight decay 前准备的短例，是明确**逐检查点按独立 ID 验证择 LR 后，低预训练 loss 与后训练交付的排序仍可分离，OOD/旧能力不能用 ID 选点代验**；并以不同终点均退火到零的小模型给补充控制，同时保真实轨迹混杂、适配网格与额外回归费。不另写训练配方、固定停止点或第二 owner。
- **AdaptiVocab v1：6 分，标准项证据通过；仅实际 Ch11 缺口已定点加深，非 PRE。** [§§3.2–3.4、5.1/Table 5](https://arxiv.org/html/2503.19693v1#S3.SS3)确认旧 tokenizer 后递归拆撤下项、贪婪匹配最长 n-token（不保证全局最少切分）；同一 n-token 的独立输入行偏末 constituent，独立输出行偏首 constituent。前者用于读过整段后接续，后者用于在旧前缀预测整个新 token；只是位置先验，不等真正执行旧的多个 Transformer 步，也不能直接把两个不同值写进一份 tied 权重。两矩阵加首尾 block 微调是作者路径，其余冻结，7B/单 A6000 48GB/约四小时不泛化。Table 5 同带 FT 的 Mean/Exponential 自动均分 3.07/3.16，Accept 同 4.19，不能从合并消融分辨两端贡献、推广到任何语言或断言指数一定优于均值；低频撤下项在目标语料少见，其中一些是非英语词，不证原支持语言无损。Table 2 的 History 与 Games 反侧及 Table 4 的 .62/.64 做限定；§4.2/Table 4 署为有给定文本的 QA，而 §5 称 closed-book，Appendix D.2 示例含 Context 字段但最终模板展示不完整，故只写“该 QA 协议下”，不认证闭卷知识保留。实读 `MODEL-TOKENIZER` Ch11 §「Vocabulary Adaptation 是 Tokenizer 与 Checkpoint 的联合迁移」489–499，并对照 473 的动态 codebook 输入/输出职责：已有共同 ID、迁移/拆分/回退与 untied 独立读出，但未给**同一静态替换项的两端相反位置先验**。这一个例子可窄拟于 491 迁移与回退段之后、493 跨 segment 蒸馏前；不重讲联合迁移、不要迁往 Ch12，不签未写的精确稿。
- **TokenHSI v1：6 分，标准通过／仅报告。** [§§3.3–3.4、4.2/5](https://arxiv.org/html/2503.19901v1#S3.SS4)中基础本体 tokenizer 与共享主干等组件冻结；组合保旧 task tokenizer，再训练新 task tokenizer、零初始化动作头 adapter 和每任务新判别器。Table 2/Fig. 3 是从已持箱初态的组合，与从零/CML 单或双先验比较，不含完整拾取前段；组合结果也不是每项领先（sit+carry 的 CML 成功率 96.7，高于此法 96.3）。长链另加高度图 tokenizer、迭代适配并由 FSM 选任务，§5 明确非自主，另付模拟/奖励工程。实读 `MULTIMODAL-EMBODIED-VLA` Ch26 1222 的物理提交权与 1342–1346 共享 behavior prior、任务表示/自动机条件：现文不把可表示/可路由当可执行或安全。具体模拟配方留报。
- **PS3 v1：7 分，深入通过／仅报告。** [§§2.2/3.1、4.2/4.4、7.2/9.1](https://arxiv.org/html/2503.19903v1#S2.SS2)确认先粗视图与轻量高分辨率旁路打分，后用同 ViT 编码入选 patch，并逐层读对应的低分辨率 KV；VILA-HD 的 top-down 取用户最后文本 token 的最后层状态。Fig. 7 可多轮选读，但 §9.1 每组高分辨率 patch 只共享低分辨率上下文、**彼此不在该 ViT 上互读**，不是单次密集 4K 等价。Table 1 的 729 是固定高分辨率 patch 数下比较 756/1512，不是整链等算量；提高覆盖还要付低分辨率路径、旁路打分、局部重复编码和重进 LLM。Table 7 recall 只在同标签生成管线的留出切分，密集文档任务与细小目标的退步保留。实读 `MULTIMODAL-REPRESENTATION` Ch23 §「删除层深、数值接口与剩余读取权限」2174–2182，已有前端与 projector/LLM 后剪的费用和证据丢失分责；同 ViT 复用与该 ROI 对照不另改章。
- **CalibQuant v2：重要修订，深入通过／仅报告，不重复评分。** [v1 §3.3](https://arxiv.org/html/2502.14882v1#S3.SS3)已有按 head 等分组、分位数和显式还原；[v2 §§4–5](https://arxiv.org/html/2502.14882v2#S4) Eq. 6 的 Q 侧吸收针对**同量化码**的实数等价，Eqs. 7–8 另有范围重映射及网格选定后固定的校准参数。对同一完整 softmax 行，公共平移抵消；仅一部分视觉 logits 施加则会改变视觉/非视觉的相对竞争。§4.3 部分 cache 量化，不足以鉴定真实校准 mask 或退化区间实现，不能把前者/后者任何一种当全模型已验事实，也不等 native 1-bit arithmetic。Table 4 固定 1-bit 的 CIDEr 1.231/1.194，去 value channel-wise 的 SPICE .235 仍高于 .231；Fig. 3/附录 Tables 5–8 是 H100 的各显存预算最大 batch、3328/8192 视觉 token 的 decode 吞吐，不是同 batch kernel 或完整请求。实读 `INFER-KV-CACHE` Ch45 146、1294–1298、1412–1414，现文已有共同平移边界、向 Q 搬变换/避免重建及单独 logit 补偿，并对物理读取费用另验；本版实现边界和反侧留报。

## RayFlow v2 定点排除

原榜 [Replacement #782](https://web.archive.org/web/20250326124517id_/https://arxiv.org/list/cs/new)确实指 [2503.07699v2](https://arxiv.org/html/2503.07699v2)。实比 [v1](https://arxiv.org/html/2503.07699v1) 和 v2 的 HTML 差分：除版本/资源路径，另有作者贡献/通讯脚注与附录 B.3 方差最小化命题的证毕符移到下一段。作者稿的“术语拼写”不必保留，该句、`q*` 公式和证明结论未改，§3 方法、§4 实证表/图注未见差额；不称图资产逐像素已验。**无重要修订，不重列、不评分、不改前一窗 Seed 归属。**

本批只签必要证据和以上具体处置；四项仅报告，两项可按上述窄边界准备实际拟文，均无 PRE/POST。未改作者稿、Books、State 或索引；不签整日，也不代作者来源工作。

## Ch11 与 Ch28 精确 Books PRE

复核者：Mencius（Codex，本日非作者）。**两处 PRE 通过，可按 [BOOKS_HANDOFF.md](BOOKS_HANDOFF.md) 原文落稿。** 本次签收的完整拟案 SHA-256 为 `0fec0d01b5cef971dd89005e2b9ef937d76718d1c4eb9362d7eafa2b4b49a0ef`；复读实际章节，两个写前 SHA-256 与作者记录逐字一致。

- **Ch11 `MODEL-TOKENIZER`：批准一段。** 写前 SHA-256 `5bf7e9caee4bcae958dd7a8fdbc91f86ba2dcdd23d284d56ff8c5e7075ba7fbd`。实读[联合迁移小节](../../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移) 489–499：左侧为旧参数映射、恢复行为及「这是一种高效初始化而非 training-free transfer」的限制和回退（489、491）；右侧为「映射新embedding之后」的共同 segment 蒸馏、独立 LM head 及验收（493）、后接 contextualized representation 初始化与切分回归（496、498）。只在 491 与 493 两段之间加拟文整段，不改两侧。现有独立 head 不等于已讲同一合并 token 的相反位置先验：[AdaptiVocab v1 §3.3/Eq. 1](https://arxiv.org/html/2503.19693v1#S3.SS3)支持独立输入行偏末端、输出行偏首端；不是旧 token 逐步计算的等价迁移，tied 权重不能直接写两个值。Table 5 是带适配的联合对照，不能隔离两端；保原覆盖语言回归及回退。仅批准拟文及其 `SF-2025-ARXIV-2503-19693` 标记。
- **Ch28 `TRAIN-PRETRAINING`：批准同段两句，不是已有覆盖。** 写前 SHA-256 `0d807ce21f829c69d6dde7c1fd64a3fc40986fd716cd54d5196649b56f4eff92`。实读 [learning-rate schedule 小节](../../../../../books/part-04-training-system/28-pretraining.md#learning-rate-schedule-为什么决定训练轨迹) 1549–1555：左侧的 SFT 更新尺度对照、同轨迹 cooldown 与 KL 相关及联合验收矩阵仍成立；只在 1551 内「也不足以普遍取消 decay。」后、「预训练收敛优先」回退句前插入拟案两句和 `SF-2025-ARXIV-2503-19206` 标记。右侧回退句及下一段 1553/1555 的 pretraining weight decay 独立控制轴与费用均不改。现文已有联合验收；独有差额是 [Overtrained v1 §3.2](https://arxiv.org/html/2503.19206v1#S3.SS2) 与 [§3.4.2/Fig. 6](https://arxiv.org/html/2503.19206v1#S3.F6) 的有限反证：同为 30M、不同预训练 token 预算，各自从零训练并在自己的预算终点衰减至零，再各自按域内验证择微调 LR，微调后部分任务的域内或旧分布 C4 困惑度仍会升高。C4 是保留代理；终点 LR 一致只排一个混杂项，不等同整条 annealing 轨迹一致，也不产出通用停止阈值。

以上只签指定字节版拟文的 **PRE**；不是实际写后 POST 或整日验收。未改 Books、日报、作者拟案、State 或 Git 索引。

## 第二轮主题及同义入口：独立准入

复核者：Mencius（Codex，本日非作者）。仅核 [该轮 14 个具名提案及代表排除](DISCOVERY.md#第二轮主题及同义入口)。实读 [03-26 12:45:17Z 官方原榜回放](https://web.archive.org/web/20250326124517id_/https://arxiv.org/list/cs/new) 原档，SHA-256 `0ef2440cad427436ee9d0e53d19f017e776e2e125a58b02d76da40794898bc64`，北京 03-26 20:45:17；逐位核 New 身份、完整题摘和对应精确 v1，补读必要机制段用于下列校正。归属依据原榜，不用提交时刻，未证明任何家族全球首公开。此轮不重做首批、Replacement 或全榜。

| 原榜／精确原件 | 独立准入及正式审阅边界 |
| --- | --- |
| #22 [SplitFrozen](https://arxiv.org/html/2503.18986v1) | **2+2+2=6，标准。** 冻结终端段，只传其前向产物；服务端 LoRA 与拆分反传的流水是两件事。比较终端与整轮费用、不同数据偏斜/GPT-2 与 Llama 工作负载，不能以不传原始记录认证激活隐私。 |
| #25 [HAT](https://arxiv.org/html/2503.18989v1) | **3+2+2=7，深入。** 端侧首尾段加蒸馏 adapter 组成 draft，云端用中间段参与验证。§III-C 动态选的是 **prompt chunk 大小**以流水化传激活与云计算，不是按段重选模型层切点。正式分开 prefill 的 TTFT、生成的 TBT、上下行流量和验证/接受规则，不能用传 hidden 认证保密或直接宣称同分布。 |
| #108 [Shared Low-Rank Personalized RLHF](https://arxiv.org/html/2503.19201v1) | **2+2+2=6，标准。** §4.1 是跨用户 reward 的共享因子与用户专属因子，不是用户 policy 各自 LoRA。样本复杂度照 §4.2 的偏好与参数假设，另验用户级表现，不以整体平均代表低数据用户。 |
| #174 [Substance over Style](https://arxiv.org/html/2503.19328v1) | **2+2+2=6，标准，仅评估。** §7.5 同 155 段会话的本人反馈、三位专家的回读与单一 LM 评审，客观目标与主观偏好的一致性不同；也不是专家与用户一概不合。保用户级样本（五次会话并非五个独立用户）及组别边界，不做健康建议、疗效或通用风格判断。 |
| #187 [QUAD](https://arxiv.org/html/2503.19353v1) | **3+2+2=7，深入。** 校准激活的 SVD 方向划出高精度残量，主路径低比特，再用该高精度分支适配。§§4.1–4.3 的变换等价不认证量化无损；对照 W4A4 与混合设置及残量开销，分别给保留相对准确率、packing、在线变换和 kernel 测量。 |
| #207 [Flow/RBF](https://arxiv.org/html/2503.19385v1) | **3+2+2=7，深入。** v1 已有推理期 SDE／interpolant 转换和跨步预算滚存，分开它们与奖励/粒子选择；单看总 NFE 不能代替奖励评估费或墙钟。后发 NeurIPS 制品、[作者仓 04-21 实现发布](https://github.com/KAIST-Visual-AI-Group/Flow-Inference-Time-Scaling/)不能替代 v1 协议或倒填下一次修订。 |
| #267 [VectorFit](https://arxiv.org/html/2503.19530v1) | **2+2+2=6，标准。** §3 所称 singular vector 是存对角奇异值的向量，另有 bias，并非训练左右奇异基；自适应冻结改变活动向量。高秩可来自多个方向被非零更新，不等任意高秩矩阵；区分模型实际有效秩、分解一次性费用、训练显存与部署折叠。 |
| #277 [SynthLLM](https://arxiv.org/html/2503.19551v1) | **3+2+2=7，深入。** 引用文档筛选、跨文档概念重组再生成问答是数据机制；§3.2 的约 300B 是收益开始递减，8B/3B 的 1T/4T 是拟合近上限估计而非分别实测最优点。分别核模型/真实 token 暴露、数学分布与去重、拟合目标及 teacher 费用，不能写成通用预训练 loss 下限。 |
| #296 [Optimizing Inference Time Objectives](https://arxiv.org/html/2503.19595v1) | **3+2+2=7，深入。** 在 RL 目标内定义 k 样本联合收益，pass@k 与投票分别核，不把 leave-one-out 控制变量与有偏替代目标合账。保训练采样预算、测试 k、单样本反侧，投票要求能聚合答案；不是所有题都能验最优样本。 |
| #361 [Picard Consistency Model](https://arxiv.org/html/2503.19731v1) | **3+2+2=7，深入。** §§3.1–3.4 先拟合原 Picard 迭代轨迹的终点，再通过特征或 LoRA 权重切换回原更新。理论极限依赖原算子条件，不等任意有限步、容差或图像质量精确。核同容差/同输出及训练轨迹、单轮并行硬件和搬运成本。CVPR 后发原件不替代 v1。 |
| #379 [PyGraph](https://arxiv.org/html/2503.19779v1) | **3+2+2=7，深入。** §§5.1–5.4 分别是图感知数据放置、参数间接寻址减重放拷贝、运行时 profile 后选择 capture/不 capture；“依据 profiled 成本选择”不等静态证明任何 shape 都获益。核捕获和准备摊销、负收益实例、CPU/GPU 条件。 |
| #386 [PAVE](https://arxiv.org/html/2503.19794v1) | **2+2+2=6，标准。** 既有 video LLM 外的 adapter 接音频／3D／多视角等 side channel，不等模型自主发现新模态。额外 FLOPs 指标核 Appendix B.5 的分母，把外部提取器、时序对齐和端到端费用与 adapter 参数分开。 |
| #419 [Scaling Evaluation-time Compute](https://arxiv.org/html/2503.19877v1) | **2+2+2=6，标准。** 分步/整答判分和融合后 rerank，过程分不是人工验证；Fig. 3 的 Best-of-8 与 Best-of-64 以及 Appendix C 的参数量×token 只是相对计算代理，不能换算成实测时延或等总服务费用。核同一候选池、难度切片与推理成本归属。 |
| #427 [Scaling Down Text Encoders](https://arxiv.org/html/2503.19897v1) | **2+2+2=6，标准。** 在生成任务监督下蒸馏小 T5，按视觉质量、语义及文字渲染构数据，不是仅用小 LM 替掉原模型。把 encoder 参数尺寸、不同文本理解及整条生成显存／时延分别对照；“50 倍小”不是画图快 50 倍。 |

代表排除：实读 **#139** [MARS](https://arxiv.org/abs/2503.19271v1) 题摘，有三类角色与遗忘曲线记忆，没给可隔离的职责/记忆更新收益，按现有题摘不深入；**#316** [蒸馏数据集](https://arxiv.org/abs/2503.19633v1) 有按题型不同的校验、去重及 SFT 制品验收，但换模型/数据的榜分不是清理或验证粒度单因素反证，保发布价值不准入；**#300** [CoT prompting](https://arxiv.org/abs/2503.19602v1) 保留一示例与 n 示例的非单调观察，题摘未给可迁移的新算力控制或同费用闭环；**#259** 四阶段 VLM 及 **#140** 多源对话各有掩码或融合机制，不能从所示任务改善推成新通用接口。以上是题摘层限域排除，不声称全文无贡献。

本批准入 **14 项（标准 7、深入 7）**；未签正式证据、Books 或整日，未改作者文件、其他日期、Books、State 或索引。

## Ch11 与 Ch28 实际 Books POST

复核者：Mencius（Codex，本日非作者、非写稿人）。**两处实际写后复核通过。** 对照 [BOOKS_HANDOFF.md](BOOKS_HANDOFF.md) 已签版本，SHA-256 `0fec0d01b5cef971dd89005e2b9ef937d76718d1c4eb9362d7eafa2b4b49a0ef`。两处批准文字连同各自来源标记均逐字匹配，且各出现一次；以下逆向复原仅在内存中进行。

- **Ch11 `MODEL-TOKENIZER`，AdaptiVocab：POST 通过。** [联合迁移小节](../../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移) 实际新增第 493 行。实读左侧 489/491 的新 ID 参数映射、适配与回退条件，右侧 495 的共同 segment 蒸馏、tied/untied 接口和后续 498/500 的表示初始化与分词回归；仍是先给参数初值、再适配并验收，不把输入偏末端、输出偏首端当作 tied 权重可直接同时实现，或把联合对照当作两端消融。实际 SHA-256 `0146d7c133ebbb09b1779ccd92103e7b2a7aa88979fa3537a9b71ac8ea8bc39b`；仅去掉该新增段（含 `SF-2025-ARXIV-2503-19693`）及其后空行，恢复写前 SHA-256 `5bf7e9caee4bcae958dd7a8fdbc91f86ba2dcdd23d284d56ff8c5e7075ba7fbd`。
- **Ch28 `TRAIN-PRETRAINING`，Overtrained：POST 通过。** [Learning-rate schedule 小节](../../../../../books/part-04-training-system/28-pretraining.md#learning-rate-schedule-为什么决定训练轨迹) 实际在第 1551 行同段加入两句。实读左侧 1549 的 SFT 更新与 cooldown 相关性、1551 的联合验收矩阵及原 1B–3B 对照的因果限制；新增的同为 30M、不同预训练 token 预算、各自末端衰减至零与各自按域内验证选微调 LR，只消去末端 LR 这一混杂项，不把部分任务反退写成全局定律。右侧仍接 1551 原 warmup–decay 回退句以及 1553/1555 的独立 weight decay 控制轴与代价。实际 SHA-256 `064234f61ad7c04fdb13ef1f05fb7afe11958c0f273706e67fad73707cfde1f1`；仅去掉两句及紧随其后的 `SF-2025-ARXIV-2503-19206` 标记，恢复写前 SHA-256 `0d807ce21f829c69d6dde7c1fd64a3fc40986fd716cd54d5196649b56f4eff92`。

两章限定路径的 `git diff --check` 与 `git diff HEAD --check` 均退出 0、无输出。仅追加此 POST 回执；未改 Books、日报、作者拟案、State 或 Git 索引，不签整日。

## 后批前五的正式证据与三处 Books 比差

复核者：Feynman（Codex，本日非作者、非书稿写入者）。对读 [EVIDENCE_2.md](EVIDENCE_2.md)、[日报 §3/4](../../27/README.md#3-候选与判断) 与下列精确 v1 的必要正文、表和附录。原榜身份和北京时间 03-26 归属沿用本页本轮准入，不重定日期。三个 6 分项按标准审阅；两个 7 分项只在验证路径、量化适配和计时反例深入。未复现、未跑代码或硬件。

### 正式证据

- **#22 SplitFrozen，6 分：通过，仅报告。** [v1 §§III–IV、Tables II–III](https://arxiv.org/html/2503.18986v1#S3)。不同终端算到不同的冻结层，服务端按切点补齐冻结前向至公共可训练段，再洗牌并做后段 LoRA 与反传。冻结省的是终端反传、梯度回传和本地更新，流水才重叠终端前向、上传与服务端训练；不能省略激活和标签边界。§IV-A 的四张实体 RTX 4090 是实验宿主，一台等效服务器与十个异构终端是 600 Mbps 模拟拓扑，不是十台实体终端实测。作者同步时把两层硬件口径拆开；GPT-2 small 的 IID／非 IID 分类与 Llama-3.2-1B 的 GSM8K 各保自己的比较组。
- **#25 HAT，7 分：实验与核心机制通过，作者需修正验证表述。** [v1 §§III-C–E、IV-A–D、Tables IV–V](https://arxiv.org/html/2503.18989v1#S3.SS3)。上述“终端持有首尾层”和日报“云校验”改成：端侧保留原模型前部 decoder 层和**同一原输出头**，蒸馏 adapter 仅用于 draft；验证把浅层 hidden 上行，经云中段后将深层 hidden 下行，端侧原输出头完成 target 结果并据其匹配接受。§III-D 的例值 0.6 是 draft 提前停止阈值，不是 target 验证门限；正文描述匹配 target 结果，不提供标准随机接受／残差采样保分布证明，不照录 §IV-C 的简写作为接受规则。§III-C 调的是 prompt 块，不重切 decoder。§III-E 只在返回的修正 token 命中时复用预备草稿，未命中的计算仍花费。30 台 Jetson（20 Xavier、10 Orin）是整机平台，3 台 Orin/8 张 A6000 是动机配置，§IV-B 是 4 GPU 流水与 Poisson 负荷，Table IV 的 SpecBench 2.06 接受长度／相对 U-shape 1.65× decode 仅单终端去排队；不拼 Table V 消融，不外推链路、隐私或保分布。
- **#108 Shared Low-Rank Personalized RLHF，6 分：通过，Ch31 已有覆盖。** [v1 §§3–5、Algorithm 1、Fig. 1](https://arxiv.org/html/2503.19201v1#S4.SS1)。共享/私有因子参数化的是 reward。离线下游目标对每个用户在自己的 reward 置信集合取最坏值，优化相对该用户参考策略的收益；依赖模型、有限奖励与策略覆盖假设，不是任意用户或任意分布的保证。§5 以训练标注量最高的五位评审为样本，按人下采样至每人 5,373 个训练对、1,238 个验证对；Llama-3 8B、GPT-J 6B 是 held-out preference 预测，不是鲁棒 policy 实验或满意度。日报补上“五位高标注量”的限制，零／少数据分组回归只能作为验收要求，不是实测结果。
- **#174 Substance over Style，6 分：通过，仅报告评估。** [v1 §§6.1、7.4–7.5、10，Tables 2–3](https://arxiv.org/html/2503.19328v1#S7.SS5)。31 位英语参与者各试五个 agent，顺序随机；155 段不是 155 位独立用户。三专家分别读同一批记录后取每段均分，单一 Gemini 2.0 Flash 是另一读数。Table 3 的模型–用户 ICC：SMART 0.41、CUQ 0.21、WAI 0.16、CEMI 0.26；专家–用户 SMART 0.48、CUQ 0.52。应按这些量尺写相对一致性，不能把 ICC 写成总体满意度或风格准确率。§7.4 混合效应模型的 SMART 条目未显示与满意度显著关联，这不是不可用或零因果效应的证明。Ch66 已覆盖独立人评和模型裁判偏差；单次实验无实际效果或长期可替代性结论。
- **#187 QUAD，7 分：主体与反例通过，作者需补训练参数和附录定位。** [v1 §§4.1–4.4、5](https://arxiv.org/html/2503.19353v1#S4)、[附 D](https://arxiv.org/html/2503.19353v1#A4)、[附 E](https://arxiv.org/html/2503.19353v1#A5)。用校准激活的主奇异方向分出额外高精度维；实数线性分解等价不授权舍入后无损。§4.3 的适配不只训练 U-type 高精度子矩阵 `W_r`，也更新 U/D 两类量化权重的 scale；混合 W4A4/A8 保 D-type 激活 INT8、KV 全精度，附 D Table 6 的百分比是该表 INT4/INT8 GEMM 分工，不是全模型位宽、时间占比或略去高精度支路的依据。Fig. 7 只为 Llama-3-8B 的 2048-token prefill；Fig. 8 在**附 E**，Qwen-2.5-7B 同样长度的在线 Hadamard 可慢于 FP16，所试低秩替代不是 §4.3 那个受训 `W_r`。两组不能拼成通用净速或全链无损；保分解/校准、微调、packing 与两路合流费用。

### Books 实际比差

- **HAT → Ch48 `INFER-SPECULATIVE-DECODING`：有窄差额，待作者逐字 PRE，不写书。** 实读 [Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md) 的 WISV 与 HyCo 邻段：WISV 已有候选／hidden 往返与 RTT、严格/近似接受；HyCo 已把 proposal 用的原生 MTP head 放到终端，但最终 sample 仍由 target 决定，迁出去的不是 target 最终读出。只补“同一 target 的固定三段放置中，首段和最终输出头在同一端，云仅计算中段；draft 复用端侧这两部分并接入 adapter，不能把云回包当已提交 token”。拟位在 HyCo 的精度、链路和回退段之后、`声学草稿让验证分成两级仲裁` 之前，回读期间章节有并行更新，逐字 PRE 时重新核两肩。保双向 hidden、端侧读出与错猜候选的成本；链路或端侧预算不合时可回到已验的共置 target／普通 draft。动态 prompt 块只留报告，不复写通用调度、近似接受或隐私段。
- **Personalized RLHF → Ch31 `TRAIN-RLHF`：已有覆盖，不提 PRE。** 实读 [Ch31](../../../../../books/part-04-training-system/31-rlhf.md) 当前 346–352 的共享 reward basis、个体 support/query 适配、低支持用户反侧，及 1432–1434 的置信 RM 集、相对 reference 的最坏期望差和三项前提（reference 可行、真 RM 在集合、确实求解 max-min）。两处已分别拥有共享与下游保守选择。该 v1 将共同/个人 reward 因子和逐人 reference 连在同一理论设定里，实证只到 reward 预测，不能据此补成已验收的逐人 policy 改进；具体公式和五位评审边界仅保报告。
- **QUAD → Ch49 `INFER-TENSORRT-LLM`：有窄差额，待作者逐字 PRE，不写书。** 实读 [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 2634–2638 的 W/A 共享保真子空间和校准样本稳定性、2941–2953 的 `Q+LR` 和校准顺序，以及 1981 起的训练—导出一致性。现文已覆盖“高精度分支保护方向”和“低秩补偿与量化联合构建”，不再写这两条。只补“同一 activation-SVD 分支是低比特模型的微调接口：更新 U-type 的高精度 `W_r` 与 U/D 的量化权重 scale，不新叠普通 LoRA；共同导出坐标、`W_r`、scales 和真实消费者”。拟位在 2636 当前 AQNM 限制及回退段之后、2638 “保留更多二阶相关性……”之前。保输入分布不变只是局部近似前提、适配/执行/质量回归都收费；漂移或无匹配 consumer 时保已验量化路径或更高精度。非二幂 Hadamard 反例保报告，不另写低秩替代或 TensorRT 支持。

只签上述五项正式回读及三个 Books 比差；作者修订尚未回读、两处拟位未签 PRE/POST，既有 Ch11/Ch28 POST 不重做，其余九项与整日均不在本次签收。

## 前五项补正与 HAT、QUAD 逐字 PRE

复核者：Feynman（Codex，本日非作者、非书稿写入者）。对读 [后批证据实际改稿](EVIDENCE_2.md)、[日报 §3/4](../../27/README.md#3-候选与判断) 和 [两段逐字拟案](BOOKS_PRE_2.md)，拟案 SHA-256 `f88ebe4312c09f647b379e6fb483a999ccb9ba16d49907c10c6cc68e636e21ae`。只关闭上节五项具体补正与两个拟位，不重作已签 Ch11/Ch28 POST，不重开日期、其余九项、来源或整日。

- **五项补正通过。** SplitFrozen 现拆四张实体 RTX 4090 宿主与十终端/600 Mbps 模拟，GPT-2 与 Llama 工作负载不混；HAT 正文与 §3/4 已落端侧原输出头匹配，0.6 明确只作 draft 停止；Personalized RLHF 限五位高标注量评审的 held-out pair，零/少数据回归是验收建议，日报 Ch31 已有覆盖与当前 350 行共享 reward basis、1432–1434 行相对 reference 保守选择吻合；Substance 已按 SMART/CUQ/WAI/CEMI 原始 ICC 分量尺；QUAD 已补 `W_r`、两类权重量化 scale、附 D 的 Fig.7 与附 E 的独立低秩替代，未将两者或等价分解与量化误差混写。HAT、QUAD 仍为日报暂缓，未投影实际整合。
- **Ch48 HAT 逐字 PRE 通过。** [实际左肩](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L1286) 为 HyCo exact/epsilon 和链路/回退段，[实际右肩](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L1288) 为声学草稿两级仲裁标题、其下接 CTC 路径。实际整章写前 SHA-256 `4eecbe3529883601952ea1363c580f2b6062ffef24bf9380951a09c4662eaf45`，与拟案一致，两肩未被其它在途 diff 占据。复读 [v1 §III-D/E](https://arxiv.org/html/2503.18989v1#S3.SS4)，新段限定同一个 target 的中段在云、原输出头在端，adapter 只接 draft；回包不是可提交 token，没把阈值当 exactness/隐私。共享原模型部件、双向流量、端侧读出、落空草稿与共置回退均保留。只通过该整段和单一 `SF-2025-ARXIV-2503-18989` 标记。
- **Ch49 QUAD 逐字 PRE 通过。** [实际左肩](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2636) 为前项联合 W/A 子空间的 AQNM/回退段，[实际右肩](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2638) 为二阶估计方差与收缩路径。实际整章写前 SHA-256 `9b6bf7f79016c7e4cd2f3244cfd469b01add6de7b23b9563a25888cfee49e67c`，与拟案一致，两肩未被其它在途 diff 占据。复读 [v1 §§4.1–4.4](https://arxiv.org/html/2503.19353v1#S4.SS3)，增量是同一保护坐标中的高精度 U-type 子矩阵结合两类权重 scale 进入适配，不再叠通用 LoRA；保坐标/scale/两路消费验证、校准分布与费用回退，不授任意浮点/量化等价、TensorRT 支持或净速。只通过该整段和单一 `SF-2025-ARXIV-2503-19353` 标记。

两个标记各只在对应拟案出现，实际章节正文均尚未出现；当前是 PRE，不授共享写权，不签 POST 或 DAY。两处由协调确认唯一 writer，实际落盘再对原文与两肩独立 POST。

## 后九项正式证据与三处 Books 比差

复核者：Feynman（Codex，本日非作者、非书稿写入者）。对读 [后九项实据](EVIDENCE_2.md#flow-与-rbf)、[日报 §3/4](../../27/README.md#3-候选与判断) 和下列精确 v1；沿用本页已签身份、日期与评分，不重新扫描目录。标准项仅取必要方法、对照和边界；深入项定点核必要公式、反例/对照。未运行论文代码或复现实验。本轮重算 `BOOKS_PRE_2.md`、Ch48、Ch49 与 `EVIDENCE_2.md` 哈希均同此前 PRE 和补正时，前五实际口径未变，继承上一节，不另签 HAT/QUAD 或其它实际写入。

### 正式证据

- **#207 Flow/RBF，7 分：通过，仅报告。** [v1 §§4.2–5、6.1、附 D.1/Table 3](https://arxiv.org/html/2503.19385v1#S5)。从固定 flow 得到带随机性的推理过程与选择策略是两层；总配额先均分，首次超过当前样本的预测奖励则进下一步并带走未用 NFE，否则从本轮粒子选未来奖励最高者。10 去噪步/500 NFE 不代表其它模型 50 步/2,500 NFE 等预算，也不包含 reward、DPS 和搬运。审美是附 D.1，不是主文 §6.2；DPS 的 aesthetic 5.795→6.438 而 held-out ImageReward 0.991→0.605（Table 3，RBF+DPS 是另行），证明代理方向可能相反，不称人评。无需改书。
- **#267 VectorFit，6 分：核心证据通过，日报 §3 必修。** [v1 §§3.1–3.2、6.2–6.4、Table 5](https://arxiv.org/html/2503.19530v1#S3.SS2)：左右奇异基固定，训练的是对角奇异值向量、以及参与的 bias。AVF 的排序依据是向量与各自初值的 L1 位移经 EMA，而非“梯度历史”；周期冻结的是 top-k **整条**参数向量（某层/模块的 Σ 或 bias），不是逐奇异方向选择，也可在下一个 AVF 点解冻。修正 §3 与证据中的“冻结部分方向”含混处。Table 5 同 0.04% 可训练参数，DreamBooth SD1.4 的 DINO/CLIP-T：VectorFit 0.642/0.289、LoRA 0.636/0.286、Full-FT 0.651/0.293；不等各任务完胜、满秩保证或全程免付 SVD/训练/导出。Ch30 差额见下。
- **#277 SynthLLM，7 分：通过，仅报告。** [v1 §§3.2、4.1–4.3、5.2/5.3、Tables 1–3](https://arxiv.org/html/2503.19551v1#S3.SS2)。以有用文档筛选、单文档/跨文档知识抽取和组合、不同模型造题与应答分工扩展训练人口。§4.3 明说没有独立验答，不误删已经做的题目去重/评测去污染。主拟合以 MATH 为限，7.4M 样本/4.5B tokens 是带留出对照的已测工作点；约 300B 递减和 8B/3B 分别约 1T/4T 近上限均来自外推，不报为实测最优。Table 2 用对方公开 checkpoint 的行不作同数据/同训练费归因。
- **#296 Inference Time Objectives，7 分：核心证据通过，证据稿两处必修。** [v1 §§3.1–3.2、5.3、6 与附 A.3/A.4](https://arxiv.org/html/2503.19595v1#S3.SS1)。条件 i.i.d. 的完整回答中，删该样本重新算组聚合是 (f(Y)-f(Y_{-i}))；删项不依赖该回答，所以普通未裁剪 score-function 下是对原组目标的无偏控制变量，非逐回答平均奖。另从全部优势再减含自身的组均值，改成删一后 (k-1) 子组效用的期望（pass@k 可写为最高与次高的特定混合），**不是“用单样本反馈代联合梯度”**。§5 的 MATH 8B、常用训练 (k=4)、评价温度/top-p 均 1；§6 主代码 CodeContests/TACO 是 Llama 3.1 70B Instruct、训练 pass@8，附 A.4 才另有 8B；并且其代码评估 top-p 是 0.95。请把这两组分别固定，保代码较强 pass@1 基线及数学 majority 的 train/test 反差，不把 group 估计式的无偏性带给 clipped PPO。
- **#361 Picard Consistency Model，7 分：通过，仅报告。** [v1 §§3.1–3.4、4.1–4.3、S7，Fig. 3/8、Tables 2–3](https://arxiv.org/html/2503.19731v1#S3)。用原 Picard 运行的中途状态监督原终点；只跑适配后的算子在 Fig.3(a) 可落不同终点。跨迭代逐步把输出混合或 LoRA 比例退到原算子，且合适切换速率才见改善，不称有限步/任意初值精确。SD v1.4 Table 2 的 2.78×/3.13× 是步数比，PushT Table 3 是实计墙钟；该表相对 25-step DDIM 列普通 PCM 2.55×、PCM-LoRA 2.71×（不能从正文约 2.7× 泛授普通 PCM），同 5-step 下 PCM 也可比 Picard 慢。两份权重/双值求值是特征混合路径的费用，LoRA 是另一实现；不能由一次训练断言推理无成本。
- **#379 PyGraph，7 分：通过，Ch49 有窄差额。** [v1 §§5.1–5.4、6.1–6.2、Tables 2–4](https://arxiv.org/html/2503.19779v1#S5.SS3)。数据放置使更多 FxGraph 合格，参数间接仅用于允许的外部输入改换搬运对象，编译期慢路实际比较可用的无图、普通图、间接图三支。与非 Triton 库共用且可能有 mutation 的参数时，不能给 Triton 端改成读另一个原地址；图内 producer 的固定产物不需额外间接。17/20 是参数数据拷贝被优化的应用人口，不是全图去拷贝或 17/20 整体加速；7/20 应用实际有选择性关闭图，微小对象 H2D pointer copy 可输给原 D2D，含库 kernel/shape/回放摊销均受限。保与有图 PyTorch2-CG 的口径，不外推厂商后端。
- **#386 PAVE，6 分：核心证据通过，消融与主路径表述必修。** [v1 §§3.3、4.4/Table 4、附 B.5](https://arxiv.org/html/2503.19794v1#S4.SS4)。不是把旁路和原视频“交织还是前置”：原方法用旧视觉 token 作 Q、对齐时间的旁路 token 作 K/V，得到同数输出并**残差相加**，LLM 输入视觉 token 数不增；`FT (interleave)` 才额外送交织 token。Table 4 同 0.5B ScanQA，interleave 23.0/71.41、PAVE visual 23.1/8.13（EM@1/表列 FLOPs），训练参数 35.1M/41.4M 不相等；附 B.5 只计 patch+LLM，不含两个 encoder。修证据这句，并在 §4 明确同长度接口，不把 PAVE 写成旁路 token 直接进入 LLM；保仅报告。
- **#419 Scaling Evaluation-time Compute，6 分：通过，仅报告。** [v1 §§2.1–2.3、4–5.2、附 C/Fig. 3–4](https://arxiv.org/html/2503.19877v1#S4)。Outcome 对整答，process 在预先切分的步骤上读条件再汇总，两路同模型均权组合是实证设定；同一模型的过程路在 Best-of-N 可低于整答，坏例中严格筛选也会降低召回。固定生成协议不等相同 N：直接评估 Best-of-64 等于比另一族更多候选，reasoning Best-of-8 自付更重评价。参数量×tokens 只是相对计算代理；不把模型互判、同源自评或混合分数作独立验证，计分段、全部候选和评价成本。
- **#427 Scaling Down Text Encoders，6 分：通过，仅报告。** [v1 §§3.2–3.3、4.2/4.6、Tables 3/5](https://arxiv.org/html/2503.19897v1#S3.SS2)。同一 latent 上分别用师生文本条件，固定生成器回归去噪读出，不是直接嵌入对齐或重训整个扩散模型。CommonText 句级 OCR T5-XXL 51.2、220M Base 35.6、60M Small 9.3；A100 Flux 8-step 无 offload Base/XXL 8.89/8.95 秒，有 offload 16.61/24.71 秒，不能把第二组速度差借给第一组。表列 23,401 MB 是 Base 路线的 pipeline 读数，不授任意 24GB 卡、分辨率、激活峰值或并发；这两种受测条件应继续分账。

### 三处实际 Books 比差（未签逐字 PRE）

- **VectorFit → Ch30 `TRAIN-LORA`：有窄差额，不扩写通用秩边界。** [现文](../../../../../books/part-04-training-system/30-lora.md) 第 433 行已分“高 rank≠任意 dense family”，527–529 已写冻结双基与轨迹漂移；不同处是把两基中间约束到对角可改固定谱坐标、并按累计位移周期冻结整个 Σ/bias 向量后重开资格，而不是固定一次截断 rank 或逐奇异方向剪枝。拟在 527 双基/中间系数段后、529 固定 plane 漂移段前；只保这个可训练状态取舍，计原 SVD、冻结规则和独立回归；没证收敛时保原固定预算/普通 LoRA。无需新理论或从高秩倒推能力。
- **Inference Time Objectives → Ch33 `TRAIN-GRPO`：有窄差额。** [现文](../../../../../books/part-04-training-system/33-grpo.md) 1204 起已分同题组统计与普通均值，且已有 Poly-EPO 的集合目标；未写的不是“多采样”或“改训练目标”本身，而是对 max/majority 的**去一重算组效用**，以及再中心化含自身优势会把原 k 样本目标换成删一子组目标。拟置在现有 Poly-EPO 的集合 credit/限制段之后，明确二值 max 在唯一成功时才给非零去一差、共识须可重算并有可信判分；保独立同题采样、无 clipping 理论边界和旧 per-response 回退。Ch20 的 test-time 评价不写。
- **PyGraph → Ch49 `INFER-TENSORRT-LLM`：有窄差额。** [现文](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 3478 起有启动期最终 storage 与跨进程真实 execution context，1491 有 captured replay 计时；这不等同“同进程 capture 时稳定的是 device pointer slot 而非每次外部 payload 地址”，可用支持间接的 consumer 把 D2D payload copy 换成 H2D pointer copy。拟在 startup storage 小节的回退段后、跨进程恢复前，或由 owner 安放同一论证中；必须保穿越 kernel 的 alias／mutation 一致性、及时发布/生存期、库函数 fallback、PCIe 小对象反侧及三路径实测，而不是写 CUDA Graph 可以任意换地址或 TensorRT 已支持。与已签 QUAD 的量化小节不是同一拟位。

本批 9 项正式回读，6 项按当前稿通过；VectorFit、Inference Time Objectives、PAVE 三项按上述精确口径待作者同步及定点回读。三处 Books 都只是比差，不是逐字 PRE 或写权；其余六项只报告。仅追加独立回执，不改主稿、Books、State、索引或独立日级状态。

## Ch48 HAT 与 Ch49 QUAD 实际 Books POST

复核者：Feynman（Codex，本日非作者、非书稿写入者）。**两处实际 POST 通过。** 依 [已签逐字稿](BOOKS_PRE_2.md)（SHA-256 `f88ebe4312c09f647b379e6fb483a999ccb9ba16d49907c10c6cc68e636e21ae`），分别实读新增、完整两肩和局部 Git diff。两处批准段逐字落地，各自 source-family 在实际章内出现一次；写后章哈希与 [作者写后记录](EVIDENCE_2.md#quad)相同。逆向检验只在内存中移除新增段和随后空行，不改章文件。

- **Ch48 `INFER-SPECULATIVE-DECODING`，HAT：POST 通过。** [实际 1288 行](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L1288)，左肩 1286 的 HyCo exact/epsilon、网络与回退保持原样，右肩 1290/1292 仍从声学草稿标题进入 CTC 两级仲裁。新增仅把同一 target 的云端中段与端侧最终读出分开，云回包仍不可提交，draft 停止不等于 target 验证；双向传输和退回已验路径保留。标记 `SF-2025-ARXIV-2503-18989`。写后 SHA-256 `441308042f7ee7891a5e7cbd6b2eed6e70df99ab4fba41328dd95b2aa46adb7f`，逆向恢复 PRE 哈希 `4eecbe3529883601952ea1363c580f2b6062ffef24bf9380951a09c4662eaf45`。
- **Ch49 `INFER-TENSORRT-LLM`，QUAD：POST 通过。** [实际 2638 行](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2638)，左肩 2636 仍是原联合 W/A 保真子空间的 AQNM 条件与回退，右肩 2640/2642 仍是有限校准样本中的估计方差、对角收缩与质量分账。新增仅将 U-type 的高精度残量和 U/D 权重量化 scale 作为适配接口，保两路消费、校准回归与费效约束，不承诺无损或 TensorRT 支持。标记 `SF-2025-ARXIV-2503-19353`。写后 SHA-256 `4989d7806aae9cb604da56b53aff0f7cd80db777971dd0b2a4c7217690c2bf35`，逆向恢复 PRE 哈希 `9b6bf7f79016c7e4cd2f3244cfd469b01add6de7b23b9563a25888cfee49e67c`。

两章限定路径的 `git diff --check` 和 `git diff HEAD --check` 均通过，仅追加独立回执。作者可同步 HAT/QUAD 的实际整合；VectorFit、Inference Time Objectives、PAVE 的后续补正和三处新拟差额不在本次检查范围，不签 DAY。

## 后九项三处窄 PRE 与三项投影回核

复核者：Feynman（Codex，本日非作者、非书稿写入者）。只核 [BOOKS_PRE_3 实稿](BOOKS_PRE_3.md)（SHA-256 `3d4538973c76170544150773a756ca7b749013eb236dd8a09a00d21907c20fde`）三段与实际两肩，以及 [日报 §3/4](../../27/README.md#3-候选与判断) / [后批证据](EVIDENCE_2.md) 的 VectorFit、Inference Time Objectives、PAVE 修正。复用前次九项证据，不重做日期、来源、其余候选或已签 POST。**逐字 PRE：Ch33 通过，Ch30、Ch49 各有一处需改后回读；三条 marker 在当时 Books 均未出现。**

- **Ch30 `TRAIN-LORA`，VectorFit：差额/位置通过，逐字 PRE 暂不签。** 实际 [529 行](../../../../../books/part-04-training-system/30-lora.md#L529) 是截断 SVD 双基固定但中间 `M` 可学习；[531 行](../../../../../books/part-04-training-system/30-lora.md#L531) 是单 checkpoint 低秩不保证跨步平面稳定。插于二者之间（拟表旧行号已漂移），保两肩及 `SF-2025-ARXIV-2503-19530`。不重复固定支集/高秩约束，新增只在对角活动状态如何分配。[v1 §3.2 式 (4)–(5)](https://arxiv.org/html/2503.19530v1#S3.SS2) 的训练强度是 `||v_t-v_0||_1 / dim(v)` 再做 EMA；Σ/bias 长度可不同，原拟文的未归一位移可改变 top-k 排序。仅将“按它们相对初值的 L1 位移做滑动估计”换成“按它们相对初值的 L1 位移除以各自向量长度，再作指数滑动平均”；后续可解冻、部署折叠的成本及退路已限定。章 SHA-256 `50767bc31af0796cf15d4a3599ca21376b6870a14e90a108346a25629a661b57`；左右肩分别 `63042fb98bf92a88b89e09d504bca45dfad659fa55fc1be8ed2ebec675a70b79`、`dceaf293680b3ba22a7ebf66ece8fffec1d44d8b8bc48e14a6379d4a70179f95`。
- **Ch33 `TRAIN-GRPO`，Inference Time Objectives：逐字 PRE 通过。** 左 [1215 行](../../../../../books/part-04-training-system/33-grpo.md#L1215) 是 Poly-EPO 条件/回退；右 [1217–1218](../../../../../books/part-04-training-system/33-grpo.md#L1217) 是模块组合、非独立全样本及其原 marker。只在中间增本段和 `SF-2025-ARXIV-2503-19595`，不移动右侧 marker。现有 1209 的 leave-one-out 是逐回答 reward 的基线，左肩是集合子集分责；拟文新增的是用同一组删一重算 max/majority 及含自身重居中改目标。[v1 §§3.1–3.2 式 (2)–(4)](https://arxiv.org/html/2503.19595v1#S3) 支持未裁剪、条件独立完整回答的期望及替代子组目标；不授 clipped PPO。成本句理解为整组判分加去一聚合，不暗示每个子组必须重跑同一个已判回答。章 SHA-256 `d423777ff1c221164671ede5a303ab4e1a2b49a00c305139bc3b4088cd2fb25f`；左右肩 `d068c12ef1003fb17839ef0a1960b10c0b667f985be3e8ebef8496e673d86865`、`9c8d43f3108af0e2d25505f4881ffff8e182c604c27292f4c1fe46bfd4b35a59`。
- **Ch49 `INFER-TENSORRT-LLM`，PyGraph：差额/位置通过，逐字 PRE 暂不签。** 插在实际 [3505–3510](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3505) 的 SGLang 原位提交及串行启动回退后、[3512–3514](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3512) 跨进程恢复标题及开场前；与 QUAD 相隔，不改两肩。拟文将固定的是设备指针槽而非每批 payload 地址，未声称 TensorRT 已有。[v1 §§5.3–5.4](https://arxiv.org/html/2503.19779v1#S5.SS3) 写的是 replay 中为调用安排指针复制，不支持“在重放前”作为图边界；改为“每次重放时，在 kernel 消费前把新地址写到固定槽”。同句组保发布顺序/存活期，且应明确该实现对同一外部输入由 Triton 与非 Triton 库 kernel 共用时保守禁用该输入的间接寻址，不只在已经观察到 mutation 时禁用；可在原别名句末补这项限定。留小对象 H2D 反侧、三路实测与 `SF-2025-ARXIV-2503-19779`。章 SHA-256 `4989d7806aae9cb604da56b53aff0f7cd80db777971dd0b2a4c7217690c2bf35`；左右肩 `2bba06b2bc3001ca7c0c64e6bdd4131861c7328c325ef85e9d3ef6a32ccedce8`、`9bcc34c4bfb9351da3f905f1c89d59749189f7ad68361d0a72b9e0cd56ff25b8`。

### 三项实际投影修正

- **VectorFit：上轮要求的对象更正已落；分母仍须同步。** §3 和证据均从逐方向/梯度历史改成冻结整条 Σ/bias，证据保固定双基与可再激活，§4 未外推任意高秩。随 Ch30 修正，将 §3 及证据的“L1 位移 EMA”同样标为按各自向量长度归一的位移；不改分、不必把 Table 5 抄进日报。
- **Inference Time Objectives：两个原口径错误均已改；两条已核反侧尚欠实际投影。** 证据正确分开原组目标/含自身重居中子组目标、MATH 8B 常用训练 k=4（评估 T、top-p 均 1）与主代码 70B Instruct 训练 pass@8（评估 top-p=.95，另有 8B）。但“收益不代表单样本同样提升”没有保留 [§6 Fig.5/Table 1](https://arxiv.org/html/2503.19595v1#S6) 的具体反侧：普通 policy gradient 在代码评估的 pass@1 强、组目标在 pass@8 强；[附 A.3 Fig.16](https://arxiv.org/html/2503.19595v1#A1.SS3) 的 MATH 8B 无偏组估计训练强、测试多数票反而略弱，也还未写。两句补在证据即可，§4 已链入；§3 的 Ch33 可同步“逐字 PRE 通过、待写权/POST”，不可先写整合。
- **PAVE：投影通过，仍仅报告。** §4 及证据均已分清原视觉 Q/旁路 K/V、同数残差修正，与 FT 交织对照；证据未把 Table 4 的不等参数当严格等预算比较。日报明确两个 encoder 未进入 FLOPs，证据保端到端 encoder/传输/对齐成本；符合 [v1 §4.4 Table 4 与附 B.5](https://arxiv.org/html/2503.19794v1#S4.SS4)，不授任意旁路或固定端到端成本。

只记上述 PRE/修正，不授权写 Books，不预签 POST 或 DAY；未改 Books、证据稿、候选日期或日报。

## Ch33 实际 POST 与 Ch30、Ch49 修正 PRE

复核者：Feynman（Codex，本日非作者、非书稿写入者）。继承上节来源及证据回读，仅复核下列实际改动。新版 [BOOKS_PRE_3](BOOKS_PRE_3.md) SHA-256 `c0eac8506f9c3aff96a9cec3114db2bba0abff88e7952c8e61da82801e809698`；在内存逆向还原 Ch30 一处和 Ch49 两处指定换句，整份拟稿恢复上节原哈希，确认 Ch33 批准段及其他拟文未变。

- **Ch33 `TRAIN-GRPO`：实际 POST 通过。** [1217 行](../../../../../books/part-04-training-system/33-grpo.md#L1217) 与签过的去一组效用段逐字一致（含末尾换行 SHA-256 `75143ee7fdd02ea58f5e50f1a5be10dfa57181c39126757df01f96bab4f2241c`），`SF-2025-ARXIV-2503-19595` 在实际章内只出现一次。左肩 1215 仍是 Poly-EPO 的条件与回退；右肩 1219–1220 仍是模块组合、非独立 rollout 及原 marker，两肩哈希均与上节相同。回读局部 diff 只见该段和空行；写后章 SHA-256 `5ac1884f25c587b8c574bf7789495def8c404f0fb85da5db48a6e5c27efb703e`，在内存删去 1217–1218 恢复写前 `d423777ff1c221164671ede5a303ab4e1a2b49a00c305139bc3b4088cd2fb25f`。仍只在未裁剪、条件独立完整回答的估计下谈无偏，保旧逐答反馈与组级独立评估。可同步实际整合。
- **Ch30 `TRAIN-LORA`：修正逐字 PRE 通过。** [529 行](../../../../../books/part-04-training-system/30-lora.md#L529) 的固定双基/可学习中间系数与 [531 行](../../../../../books/part-04-training-system/30-lora.md#L531) 的单点低秩/跨步平面漂移保持字节不变，间隔未被占。拟段只把 AVF 排序改成先用各自向量长度归一 L1 位移，再做 EMA；符合 [v1 §3.2 式 (4)–(5)](https://arxiv.org/html/2503.19530v1#S3.SS2)。按整条谱向量或 bias 冻结、可重新评估及固定对角支集的边界不变。章 SHA-256 仍是 `50767bc31af0796cf15d4a3599ca21376b6870a14e90a108346a25629a661b57`，章内尚无 `SF-2025-ARXIV-2503-19530`。
- **Ch49 `INFER-TENSORRT-LLM`：修正逐字 PRE 通过。** 实际两肩移到 [3507–3512](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3507) 的 SGLang 原位提交/串行回退与 [3514–3516](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3514) 的跨进程恢复标题和开场，双肩哈希仍与上节一致，间隔未被占。新版准确限定每次 replay 在 kernel 消费前写槽，以及同一外部输入被 Triton 和非 Triton 库 kernel 共用时禁用该输入的间接寻址；同 [v1 §§5.3–5.4](https://arxiv.org/html/2503.19779v1#S5.SS3)。保对象存活期、H2D 小对象反侧和三路计时，不授 TensorRT 已实现。当前章 SHA-256 `fc155281e7b45caa9ef27f2b5911badfdfa5f661b4498465c2c565ea5c915c5a`，章内尚无 `SF-2025-ARXIV-2503-19779`。不涉及别处 hunk 或已签 QUAD。

### 定点投影回核

- **VectorFit：通过。** 日报 §3 和 [EVIDENCE_2](EVIDENCE_2.md#vectorfit) 都已写逐向量长度归一后 EMA，并冻结整条 Σ/bias；§4 的受限高秩说法保持。
- **Inference Time Objectives：通过。** 两条反侧已实写于 [EVIDENCE_2](EVIDENCE_2.md#inference-time-objectives)，日报 §4 已链入：代码普通 policy gradient 的 pass@1 较强、组目标在 pass@8 较强；MATH 8B 无偏组估计训练较强但测试多数票略弱。原 §3“待非作者回读”现在可随实际 Ch33 POST 改为整合。
- **PyGraph：无证据反转。** 日报 §3 仍真实标暂缓，待作者协调落稿与实际 POST；§4 保地址与捕获摊销、并未声称厂商已实现。[EVIDENCE_2](EVIDENCE_2.md#pygraph) 的“待独立比差”是旧进度，可在同步本次 PRE 时更新，不是新增证据缺口。PAVE 不重开。

仅确认上述三处写入关口和指定投影；Ch30/Ch49 仍需协调写权及实际 POST。未改 Books、拟文、证据或日报，未签 DAY。

## Ch30 VectorFit 与 Ch49 PyGraph 实际 POST

复核者：Feynman（Codex，本日非作者、非书稿写入者）。**两处实际 POST 通过。** 对照上节签过的 [BOOKS_PRE_3](BOOKS_PRE_3.md)（SHA-256 `c0eac8506f9c3aff96a9cec3114db2bba0abff88e7952c8e61da82801e809698`），实读实际段、两肩及局部 Git diff。两处分别只新增已批准一段和空行，marker 各在实际 Books 出现一次；两肩哈希均同 PRE。在内存分别移除新增段及随后的空行，两章均恢复为各自写前整章哈希。

- **Ch30 `TRAIN-LORA`，VectorFit：通过。** [实际 531 行](../../../../../books/part-04-training-system/30-lora.md#L531)，左肩 529 的固定双基/可学习中间系数、右肩 533 的单 checkpoint 低秩/跨步平面漂移均保留。实际段按向量长度归一 L1 位移后做 EMA，冻结整条 Σ 或 bias 向量，不是剪独立奇异方向；保固定对角表达边界、分解与训练/导出成本及回退。标记 `SF-2025-ARXIV-2503-19530`。写后 SHA-256 `73227cbcea890d6f1f84ab046a2b9463cfb26e51f1b85fd34f5384a16cf0852f`，逆向恢复 PRE `50767bc31af0796cf15d4a3599ca21376b6870a14e90a108346a25629a661b57`。
- **Ch49 `INFER-TENSORRT-LLM`，PyGraph：通过。** [实际 3514 行](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3514)，左肩 3507–3512 的 SGLang 原位提交/串行回退、右肩 3516–3518 的跨进程恢复标题与开场均保留。实际段把槽更新限定为每次 replay 的 kernel 消费前，同一外部输入由 Triton 与非 Triton 库 kernel 共用时禁用该输入间接寻址；保生命周期、H2D 小对象反侧、三路比较及回退，不宣称 TensorRT 已实现或解决跨进程恢复。标记 `SF-2025-ARXIV-2503-19779`。写后 SHA-256 `6dab79246242f608cc7544b3643606c3ab4726f1df4194b2cf3ae482681610a3`，逆向恢复 PRE `fc155281e7b45caa9ef27f2b5911badfdfa5f661b4498465c2c565ea5c915c5a`。

两章限定路径的 `git diff HEAD --check` 通过，作者可同步这两条实际整合。本回执只追加于独立文件，不重开已签 Ch33，不复核来源覆盖或主稿，不签 DAY。

## 日级独立验收：来源及语义已核，待主稿校正

复核者：Feynman（Codex，本日非作者）。**结论：未通过当前 DAY 快照。** 实查 [日报](../../27/README.md) SHA-256 `1ea6ce9a13c869d833123a37e80a63a05b326d6a6bcc7d4209bf8412a54025d6`、[定点来源](SOURCES.md#定点补证与恢复条件)及已签批次。已核来源边界、候选及证据、七处真实整合；日级未过项是下列可执行主稿修正，并非外部覆盖中断。

### 来源、窗口与排除

- **窗口与停点。** 北京 2025-03-26 对应 UTC 03-25 16:00 至 03-26 16:00（右开）。重算 [官方原榜存档](https://web.archive.org/web/20250326124517id_/https://arxiv.org/list/cs/new)原始字节的 SHA-256 为 `0ef2440cad427436ee9d0e53d19f017e776e2e125a58b02d76da40794898bc64`，页头 03-26，三组 440／53／394。按位对上 §3 全部 20 个 ID：19 个 New v1，另 Replacement #752 CalibQuant v2（不重复评分）；无跨分类同家族重计或用提交时刻定日期。继承两轮的主题／同义入口、代表排除与具名四个 Replacement，不将 887 条转为审阅队列。
- **机构抽核。** 独立重取 [OpenAI RSS](https://openai.com/news/rss.xml)：03-26 10:00Z 的安全公告是治理/防守消息；4o Image 和 Addendum 分别 03-25 11:05Z/11:00Z，均在窗前，[历史 Index](https://web.archive.org/web/20250326184741id_/https://openai.com/research/index/)的实际卡顺序及正文一致，不重复。对读 Anthropic News 近窗和后界及 Research、Engineering 原目录字段：News 的 03-20 16:24Z 与 03-27 09:16Z/21:00Z 夹出本窗，Research 后界和 Engineering 的 03-20 卡不冒当窗发布。Google 原 Gemini 公告 03-25 17:00Z → 当窗 01:00，保新端点事实，不以未交付 2M 或榜分推新机制；[Meta Cornerstone](https://ai.meta.com/blog/cornerstone-transforming-training-llama/)原件标 03-26，属应用，未给可迁移技术对照，所述 XR 的后续 RAG 不当成已验。Qwen [Omni 原 HTML](https://qwenlm.github.io/blog/qwen2.5-omni/)四个时间字段为 03-27 00:00:45+08:00，无当窗候选；[MiMo 官披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认首个开源推理模型线在 4 月。
- **补路与外部边界。** 以正常语言头独立重取 Seed 两个官方数组：论文 15 项（03-25 ID252→04-01 ID204/268），技术 17 项（03-12→04-14 ID2129/2437）；不拿精选档或空 API 响应代替全站。DeepSeek 原提交 JSON 只见 V3 03-26 12:58:35Z，[原 diff](https://github.com/deepseek-ai/DeepSeek-V3/commit/a5d2ad229e6c7162f290f4376e2ecf6292f966c4)只是 TensorRT-LLM 示例链接转 main；对应 NVIDIA 原件在窗前，未见本窗正式 release 触发。Moonlight、MoBA 的受限窗口查询确为空，只继承已查主题切片，不外推 Moonshot 全组织。实读 Google Pubs 近档为精选/出版条目，Meta FAIR 当窗根同样是旧项目精选；Z.ai／ERNIE／MiniMax 的归档定位只见远窗，不把快照索引当实页。§2 的 14 条每日源齐，§5 把上述缺失旧目录、Dita 早部署内容和混元暂停各自隔离并给重开条件；未重试限流/验证，未扫其他日期或 Catchup。
- **排除控制。** 继承已签的同核 Dita（2024 旧机制不新；晚实验差额早公开未能绑定）、CacheOPT v2／Expert Race v2／RayFlow v2 的定点差分、#26 仅防守评价的结论，及两批八个按综述、暂缓范围、领域应用、Agent 职责与训练/评价对照分层的原题摘排除。机构样本另覆盖 OpenAI 治理、Gemini 新端点、Meta 应用、Qwen 次窗、DeepSeek 文档更新五类。不把抽检写成其余榜项全部通过，不需重扫。

### 证据、书稿与普通待办

- **证据与 Books 实际落点。** §3 的 20 个唯一版本与 §4 的 20 个原件小节逐项同序，Books 为 7 整合、1 已有覆盖、12 仅报告，无未落实的 Books 条目。继承所有分项回执；复对 CalibQuant v2 Table 4 的 1-bit 校准 CIDEr 1.231／1.194 和去逐通道 SPICE 反侧，不把同显存取各自最大 batch 说成等 batch 延迟；Inference Time 的主代码 pass@1/pass@8 与数学多数票反侧在证据中；PAVE 交织对照与两个 encoder 分母保持。实读七条 marker 均在唯一 owner 且各一次：Ch11 499、Ch28 1559、Ch48 1288、Ch49 2640（QUAD）、Ch30 531、Ch33 1217、Ch49 3514（PyGraph）。没有发现需重签 POST 的正文变化。
- **必须修 §3/4 的 VectorFit 深度投影，不改 6 分。** 实际跑 `python3 scripts/validate_research.py --report papers/2025/03/27/README.md` 退出 1：`Books 整合需要深入完成：VectorFit`。不是直接改标签：这次补核了已写入 Ch30 的有限机制所需证据。[v1 §3.2 式 (4)–(5)](https://arxiv.org/html/2503.19530v1#S3.SS2) 按向量维数归一位移再 EMA，冻结和重新入选均以整条向量为单位；[§6.3/Fig.4](https://arxiv.org/html/2503.19530v1#S6.SS3) 的 DeBERTaV3-base 对照中，移除 AVF 在 SQuAD v1.1/v2.0 的差额仅 0.2/0.5 个百分点，§6.4 限定超参依赖。DreamBooth SD1.4 Table 5 同为 0.04% 可训练参数，VectorFit 的 DINO/CLIP-T 0.642/0.289，高于 LoRA 0.636/0.286、低于全参 0.651/0.293；这个同可训练参数对照不能独立给 AVF 归因，也不证同总内存预算。作者把 AVF 的受限对照/反侧和已审成本落在 §4 或其证据链接，再把该行写为 `深入完成`，范围只限这处已确认的 Books 差额。
- **必须修三条整合跳转。** [§3](../../27/README.md#3-候选与判断) 的 AdaptiVocab Ch11 `#L493→#L499`、Overtrained Ch28 `#L1551→#L1559`、QUAD Ch49 `#L2638→#L2640`（或稳定且直达同一论点的小节锚）。其余整合跳转正确，PERSONALIZED 的 Ch31 链仍到同一小节。44 个本地 Markdown 路径/锚存在不等于精确行对得上；限定 `git diff --check` 无输出。

仅回查上述作者校正、实际 V3 输出和终态投影即可重签 DAY；当前不签通过。§5 的交接行仍是可执行项，不可提前清成仅外部保留。未改日报、证据、Books 或其他日期。

## 日级最终独立验收

复核者：Feynman（Codex，本日非作者），继承此前 Mencius 与 Feynman 的分项回执及上节日级语义实核。

结论：通过

- **三条 Books 跳转已校正。** 日报 §3 实际指向 [Ch11 AdaptiVocab 499](../../../../../books/part-02-model/11-tokenizer.md#L499)、[Ch28 Overtrained 1559](../../../../../books/part-04-training-system/28-pretraining.md#L1559)、[Ch49 QUAD 2640](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2640)；实读各行均为已独立 POST 的同一 source-family，不是只有行号存在。
- **VectorFit 深入投影已校正。** §3 保留 `2+2+2=6`，仅因 Ch30 的活动向量分配差额标深入完成；§4 现有实质证据。对读 [精确 v1](https://arxiv.org/html/2503.19530v1) §3.2 式 (4)–(5)、§6.3/Fig.4、§6.4 与 Table 5：按向量长度归一后平滑，整向量冻结且可再评估；DeBERTaV3-base 的 0.2／0.5 个百分点只属 SQuAD 两版本的消融；超参依赖、DreamBooth 同可训练参数并不隔离 AVF 或匹配总内存、分解/训练/导出成本与回退都留在正文。
- **验收依据。** 独立重跑 `python3 scripts/validate_research.py --report papers/2025/03/27/README.md` 退出 0（1 份 V3）；限定 `git diff --check` 通过。所核作者稿 SHA-256 `b1a513925ba912c4abd97dc02a761fe09775bfec3e2ddb42573bcd5f50f685e5`。前次所核 DISCOVERY、SOURCES 及两份证据稿哈希未变，复用 20 项证据、7 处实际 Books POST 和日级来源停点；不重扫原榜或扩大外部保留的覆盖声明。

上节两类必修全部闭合，无剩余普通可执行审阅。作者可同步开头状态为「完成」、§1／§6 的最终结论及 V3，§5 删除已完成的交接项，仅保原已隔离的外部保留和各自重开条件。本次只追加独立回执，未编辑日报或其他文件。
