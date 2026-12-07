# Daily Research — 2024-03-16

**规范：** V3
**窗口：** 2024-03-15 ～ 2024-03-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:12:07+08:00

## 1. 结论

**先分清 KV 为何变快。** Bifurcated Attention 保留原历史和统一归一化，只改变同一前缀被多个解码分支读取的方式；Keyformer 改的是淘汰规则；DMC 则训练模型把相邻状态合并为新状态。只有第一条在原公式下等价；另两条都须独立验收长程信息保留。可装 batch 增大也不等于固定负载或生产 SLO 下延迟同比改善。

**中间推理可以用普通后文训练。** Quiet-STaR 不需要给普通文本人工补推理轨迹，而用真实后文的预测表现训练离散中间步骤。该机制已整合到 Ch28；现有文本保留连续 latent 的另一条路线，也不从局部收益推解释真实或同算力优势。

本窗按唯一家族计 27 项：25 个 v1 与 2 个重要修订，完成 21 项标准和 6 项深入审阅；未运行代码或复现实验。Ch28 一处已整合，已有覆盖、仅报告与历史来源保留见下文。420/50/268 是原榜分组行数，不是候选或全文审阅数。

## 2. 来源覆盖

精确来源、停止位置、日期去重及排除例见[发现记录](../_sources/daily-20240316/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 实取 1,437 item，按 `pubDate` 转为北京时间定点过滤 03-15。 | 已检查 | 本窗 RSS 无匹配；不代表 RSS 外没有活动。 |
| SRC-ANTHROPIC | [模型历史目录](https://www.anthropic.com/news/models)、[Haiku 日期锚](https://www.anthropic.com/news/claude-3-haiku)与官方域名的 03-15 模型/训练/Agent 定点补检。 | 已检查 | 本窗未定位新机制发布；不把 03-13 可用性公告重算。 |
| SRC-GOOGLE-AI | [DeepMind 历史第 9 页](https://deepmind.google/blog/page/9/)跨过三月；[Research Blog 三月目录](https://research.google/blog/2024/03/)唯一 03-15 命中是 HEAL 医疗公平性评估，按主题排除。 | 已检查 | 目录与主题切片内的判断，不代表无日期论文总库。 |
| SRC-META-AI | [FAIR / AI at Meta 历史第 8 页](https://ai.meta.com/blog/?page=8)相邻条目为 03-20、02-15，目标日未命中。 | 已检查 | 只支持该目录。 |
| SRC-QWEN | [官方博客第 8 页](https://qwenlm.github.io/blog/page/8/)三月窗口由 03-28 与 02-04 夹定。 | 已检查 | 该目录未见本窗发布。 |
| SRC-DEEPSEEK | [现行研究/新闻索引](https://www.deepseek.com/en/news/)不具早期日级列表；定点用 [DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)与 [DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)相邻作者发布确认范围。 | 受阻 | 没有本窗官方技术目录，不推断零发布。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)实际日期目录止于 2024-05-29，[作者组织](https://github.com/MoonshotAI)仅补长上下文/Agent 方向。 | 受阻 | 无本窗目录或具名可恢复条目。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未重新访问。 | 受阻 | 暂停不是零命中；用户恢复授权才重开。 |
| SRC-ZAI | [Research 首查](https://www.zhipuai.cn/zh/research)与[官方发布说明](https://docs.z.ai/release-notes/new-released)是更晚的已迁移日期列表。 | 受阻 | 不能据现行页补出目标日 GLM 目录。 |
| SRC-BYTEDANCE-SEED | [官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)按年和分页实读论文 47 条、博客 2 条的源日期，无 03-15 日期命中。 | 受阻 | 论文总数报 52、博客报 31；实际返回不全，详见 §5。 |
| SRC-BAIDU-ERNIE | [研究日期目录](https://ernie.baidu.com/zh/research/)可验初始日期最早 2025-06-30；[ERNIE 组织入口](https://github.com/PaddlePaddle/ERNIE)不能补出早期目录。 | 受阻 | 没有本窗原始技术目录。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://mimo.xiaomi.com/)和[首代模型技术稿](https://arxiv.org/abs/2505.07608v1)属于 2025 年以后的来源。 | 不适用 | 只针对 MiMo，不否定同期其他小米研究。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术目录](https://agent.minimax.io/docs/techblog)可见日期均晚于本窗。 | 受阻 | 无 2024-03-15 日级史料。 |
| SRC-ARXIV | [官方 Fri, 15 Mar 2024 CS 公告快照](https://web.archive.org/web/20240318002158id_/https://arxiv.org/list/cs/new)按主题切片读题摘并定点审查重要 Replacement。 | 已检查 | 归档采集晚于公告日；来源日期取榜单标签，不取捕获时钟。公告也不否定正式在先公开。 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/mm1-methods-analysis-insights) | 定点身份核对 MM1 同族。 | 已检查 | Apple 日期只有 2024 年 3 月，不提供日级独立日期。 |
| 表外：[HAL](https://hal.science/hal-04500345v1) | Cyclic DP 已在先公开，HAL 的在先公开字段见发现记录。 | 已检查 | 无。 |
| SRC-MLSYS | 定点核 Keyformer [后来正式论文](https://proceedings.mlsys.org/paper_files/paper/2024/file/48fecef47b19fe501d27d338b6d52582-Paper-Conference.pdf)的版本身份，未扩扫会议。 | 已检查 | 无。 |

其他按需入口无独立会议批次、框架 release/RFC 或必要原件触发，暂停的 OpenReview 定点未访问；不检查每周组，不用 Catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Thermometer](https://arxiv.org/html/2403.08819v1) | 2024-03-15 | 从其他已标任务学习给未标目标任务估计校准温度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定于可用无标签输入及任务迁移协议。 |
| [LoRA-SP](https://arxiv.org/pdf/2403.08822v1) | 2024-03-15 | 固定低秩矩阵的形状、减少参与更新的系数，而不直接降低矩阵秩；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参数预算对照，不采未实测训练资源。 |
| [NoiseDiffusion](https://arxiv.org/html/2403.08840v1) | 2024-03-15 | 把反演噪声分布修补与端点原图的信号保留分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：实图插值局部证据。 |
| [Bifurcated Attention](https://arxiv.org/html/2403.08845v1) | 2024-03-15 | 将同一前缀与私有历史分开做批量读取，减少理想 KV 读量且仍共用归一化；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse)。 |
| [AutoGuide](https://arxiv.org/html/2403.08978v1) | 2024-03-15 | 以成败轨迹首个分叉状态提取条件化规则，再按当前状态读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟家务与购物评估，不当可靠执行合同。 |
| [Semiparametric Token-Sequence Co-Supervision](https://arxiv.org/html/2403.09024v1) | 2024-03-15 | 在词表监督之外，用对比目标联合训练生成器的外部段落查询表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖标注段落及索引配置的接口实例。 |
| [RAGGED](https://arxiv.org/html/2403.09040v1) | 2024-03-15 | 实测更多证据能否帮助回答取决于 reader、标注证据在 top-k 的构成及干扰；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 reader 和文档问答对照，不固化 k。 |
| [Keyformer](https://arxiv.org/html/2403.09054v1) | 2024-03-15 | 淘汰会改变后续注意力归一口径，故把选择分数与普通 attention 分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有损保留规则的模型依赖对照。 |
| [UniCode](https://arxiv.org/html/2403.09072v1) | 2024-03-15 | 共享离散码表需协调视觉/语言的更新速度，并为紧凑视觉码增加解压监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单套视觉量化与重建配方。 |
| [Unveiling the Generalization Power of Fine-Tuned LLMs](https://arxiv.org/html/2403.09162v1) | 2024-03-15 | 将同任务跨域与换任务迁移分轨，发现生成/分类对专用 SFT 的响应不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测数据和评价矩阵。 |
| [Switch Diffusion Transformer](https://arxiv.org/html/2403.09176v1) | 2024-03-15 | 将去噪噪声级之间的关系作为训练稀疏路由的先验，而非直接平均用专家；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定图像去噪设定的路由选择。 |
| [PYRA](https://arxiv.org/html/2403.09192v1) | 2024-03-15 | 对将被合并的视觉 token 先做任务相关的 token/通道调制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ViT 分类迁移和 token 合并组合。 |
| [Texture or Shape Bias in VLMs](https://arxiv.org/html/2403.09193v1) | 2024-03-15 | 控制形状与纹理冲突后发现语言读出及指令可改变同图决策，而非完全继承视觉塔；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控 cue 的测量边界。 |
| [Selective Dual-Teacher Knowledge Transfer](https://arxiv.org/html/2403.09296v1) | 2024-03-15 | 用参考图上的教师特征差异调节旧微调能力与基础零样本能力的蒸馏来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：域顺序与参考人口依赖的持续学习实例。 |
| [Griffon v2](https://arxiv.org/html/2403.09333v1) | 2024-03-15 | 先增加视觉编码分辨率再下采样视觉 token，以分开小物体证据和语言侧长度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定位工作点，非通用 connector 优劣。 |
| [Routing in Vision-Language PEFT](https://arxiv.org/html/2403.09377v1) | 2024-03-15 | 在共同低秩瓶颈中操作跨模态输入，而非仅独立增加两侧容量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定冻结底座及视觉接入的局部结果。 |
| [GiT](https://arxiv.org/html/2403.09394v1) | 2024-03-15 | 用任务模板与位置网格把稀疏/稠密感知改成并行局部 AR 序列；2 + 2 + 2 = 6 | 标准完成 | 仅报告：输出编码/并行取舍，非通用视觉生成。 |
| [Eta Inversion](https://arxiv.org/html/2403.09468v1) | 2024-03-15 | 令 DDIM 噪声系数受时间和编辑区域约束，直接控制编辑跟随与原图保持的折中；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受 inversion、编辑器及掩码质量约束。 |
| [Rectifying Demonstration Shortcut](https://arxiv.org/html/2403.09488v1) | 2024-03-15 | 用标签替换与示例语义扰动区分利用先验和学习新映射；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类中的提示校准与局限。 |
| [MM1](https://arxiv.org/pdf/2403.09611v1) | 2024-03-15 | 在给定视觉 token 数和分辨率时隔离 connector，分测几类预训练数据的 few-shot 作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部控制对照，不形成普适混配或接口规则。 |
| [Video Mamba Suite](https://arxiv.org/html/2403.09626v1) | 2024-03-15 | 分开时序、跨模态及主干上的 SSM 代换，提供同适配下时序块替换对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频理解算子/任务条件，不改生成或世界状态合同。 |
| [Quiet-STaR](https://arxiv.org/html/2403.09629v1) | 2024-03-15 | 把普通真实后文变成离散中间步骤的优化信号，无需每段都有带答案的示教；3 + 2 + 2 = 7 | 深入完成 | 整合 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#latent-reasoning-要分开路径优化与表示空间约束)。 |
| [3D-VLA](https://arxiv.org/html/2403.09631v1) | 2024-03-15 | 在三维输入与动作之间同时训练语言动作表示和像素/点云终态解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标条件与闭环预测不能互相代证。 |
| [Transformers Get Stable](https://arxiv.org/html/2403.09635v1) | 2024-03-15 | 将归一位置、前反向矩和跨 token 相关放在同一递推中，提出可训深窄解；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#从-pre-norm-到可控-post-norm问题不只在-norm-的位置)。 |
| [Dynamic Memory Compression](https://arxiv.org/html/2403.09636v1) | 2024-03-15 | 学习每层/头的在线相邻 KV 累积，正交于共享 KV 头，但要适配训练和异长执行；2 + 3 + 2 = 7 | 深入完成 | 仅报告：特定 Llama 2 的迁移、容量和质量结果，不形成通用压缩档。 |
| [Large Language Models Cannot Self-Correct Reasoning Yet v2](https://arxiv.org/html/2310.01798v2) | 2024-03-15 | 新增 GPT-4-Turbo、Llama-2 受控反馈模板对照，检验原内生纠错结论的边界；重要修订，不重复评分，参照[前版](https://arxiv.org/html/2310.01798v1)。 | 深入完成 | 仅报告：受同模型、提示与有限两轮协议约束。 |
| [Think before you speak: Training Language Models With Pause Tokens v2](https://arxiv.org/html/2310.02226v2) | 2024-03-15 | 新增同一 forward 的 pause 与额外层/头的算术对照，区分操作量、串行依赖和墙钟；重要修订，不重复评分，参照[前版](https://arxiv.org/html/2310.02226v1)。 | 深入完成 | 仅报告：算例/理论边界，不采未实测的等算力质量与延迟结论。 |

## 4. 证据与知识整合

除两项明示的 v2 修订外，以下取 arXiv exact-v1。没有用现行版本补填旧稿数据。涉及性能只采用证据实际覆盖的条件与趋势，不引用缺少可比 workload 或实现身份的 headline 倍率；未部署或复现。

### [Thermometer](https://arxiv.org/html/2403.08819v1)

§4.1–4.3、§5/Tables 1–3。从任务训练数据拟合辅助网络，对目标任务无标签输入产生温度估计并汇总；正温度放缩 logits 保持选项 argmax，改变的是概率刻度。MMLU 57 任务采用 leave-one-task-out；用目标标签拟合的 TS 只是有更多信息的参照。MRQA 的自由回答实验另有输出等价判定，不把选项温度的排名保持解释成自由文本正确率或全域可信。迁移依赖任务与底座状态，不等通用置信证书。

### [LoRA-SP](https://arxiv.org/pdf/2403.08822v1)

§3/Algorithm 1、§4/Tables 1–3。原稿在两个低秩因子内用随机二值掩码固定部分系数，而非直接将因子秩减半，也不等同只冻结一侧。Llama/Alpaca 的 5-shot MMLU 表显示可训练系数约减半时与普通 LoRA 接近、仍低于各自 full FT；RoBERTa/T5 是另两份协议。表能支持参数计数与任务质量的局部取舍；保留密集因子与梯度图时，必须另证明优化器状态、激活、显存峰值和墙钟真降，本文不采机制名称隐含的提速。

### [NoiseDiffusion](https://arxiv.org/html/2403.08840v1)

§4.1–4.3、§5/Fig. 3。ODE 反演获得的实图噪声未必像训练噪声，把极端分量限制并混入少量高斯噪声，能改善所测插值，但去噪先验与端点保真相冲；因此在带噪图像侧额外注入原始端点。噪声过大产生伪影，过小条件下出现模糊；受控图例支持这两种失效的区分，不证明任意插值无伪影或信息无损。

### [Bifurcated Attention](https://arxiv.org/html/2403.08845v1)

§4.2–4.3、§5.2.2/Figs. 6–8、Appendix E.1。共享段的 QK· 与私有段的 QK· 分别做 GEMM，拼接 score 后统一 softmax，拆分后读 V 并对两路求和。`b(m_c+m_d) → m_c+b m_d` 只是同一公共前缀下的理想 KV 读量项，不降原 attention FLOPs，也不保证逐位浮点一致或整个解码端到端同倍率。v1 在同一前缀多分支报告逐步延迟，另用 CodeGen/StarCoder 报更大抽样预算下的任务结果；这个 pass@n 变化不是模型每条答案变好。Ch45 已明确公共 KV 与私有因果部分的统一归一化及 layout 身份；不用改该算子合同。

### [AutoGuide](https://arxiv.org/html/2403.08978v1)

§3.2–3.4、§4 的 ALFWorld/WebShop 对照。对相同任务的成功/失败经验，先找动作首次分叉的历史前缀、再抽状态键和适用规则；在线先估当前状态，再提取候选规则。不把首次分叉自动视为失败因果或规则视为权限。模拟任务的同底座对比说明额外规则可能辅助决策；离线经验覆盖、状态判错、LLM 读写成本与真实工具副作用均未被这些任务结果消除。

### [Semiparametric Token-Sequence Co-Supervision](https://arxiv.org/html/2403.09024v1)

§3.2–3.3、§4.1–4.3、§6/Tables 1–2。普通词表 CE 仍学习生成；特定 `[nsp]` 位置的隐藏状态与独立段落 encoder、正负段落实例做 InfoNCE。调用方因此可在中间位置选择外部段落，而非把每份文档塞进参数；但选择质量受这些检索监督、语料和索引约束。KILT/ALCE 对照支持联合目标的受限差额，不把 Oracle/召回上限或增设训练预算的综合收益当成通用答案可靠性。

### [RAGGED](https://arxiv.org/html/2403.09040v1)

§§3–7/Figs. 3–6/Table 2。比较 BM25/ColBERT 与 Flan、LLaMa 系 reader，每个 k 分段看取到标注 gold 的样本、未含标注 gold 的样本、只给 gold 以及无上下文；检索率与回答 EM/F1 是两份指标。有些 decoder-only 工作点追加段落后反降，Flan 对更多或高质量上下文反应不同。无标注 gold 不证明所有检索段确为噪声；多跳一个 gold 不必充分，且随 k 重切分会改变分母。不能压成「decoder-only 只能用五段」或「编码器一定更多更好」；应在自己的 reader、长度和检索器上重新测。

### [Keyformer](https://arxiv.org/html/2403.09054v1)

§§2.3–3.4/Alg. 1、§4.1–4.2/Figs. 7–10。缓存先淘汰一部分位置后，剩余位置再归一化，用新权重累计排名不是原全局权重的无偏替代。作者给 score logits 加 Gumbel 扰动和温度，累计选出重要历史并保 recent 窗；该 score 与 attention 本身的供值不同，不能恢复丢掉的信息。GPT-J/Cerebras-GPT/MPT 的若干任务和等质量比较显示相同保留率与相同质量是两种对照；MPT 等质量图中的 H2O 使用另一个缓存比例。随机评分、具体模型及打分成本需复测，不采用摘要倍率作新服务承诺。

### [UniCode](https://arxiv.org/html/2403.09072v1)

§§3.1–3.3/Figs. 2–3、§4 的重建比较。堆叠量化把一个空间位置的多个码聚合成紧凑输入，再训练语言侧按上下文恢复可解码的离散码序列；视觉/语言共用词表不是无成本直接冻结旧词表。固定语言码表与双向硬切换各有重建/不稳定问题，作者缓慢同步视觉码表，再以解压做显式监督。低 token 数并未消掉全码生成和图像解码；现有 VQA 与重建不证明任意模态码可互换。

### [Unveiling the Generalization Power of Fine-Tuned LLMs](https://arxiv.org/html/2403.09162v1)

§§3–5/Table 1。数据层保持任务类别换人口，任务层则换评价目标；摘要/问题生成与分类类任务不能混成一个“遗忘”分数。原稿对具体微调与 ICL 示例结构做比较，训练时包含示例有时减轻跨域生成退化；不同任务同时变更数据、评价尺度和提示，不支持对所有 SFT 方法或底座的因果排序。

### [Switch Diffusion Transformer](https://arxiv.org/html/2403.09176v1)

§§4.1–4.2、§5 的 FFHQ 设计消融与 ImageNet-256 对照。以 timestep 为条件选择稀疏专家，并保共享路径；将各层路由输出汇总/对齐，对照 timestep 扩散先验的分布施加 JSD，使相近去噪任务更可能共享参数。改变了优化所见的任务关系，不能用普通语言 MoE 的 token 负载均衡代替。FFHQ 与类别条件 ImageNet 的质量/收敛是给定模型和训练预算的实例，不授全量端到端 batch、通信或图像生成 SLO。

### [PYRA](https://arxiv.org/html/2403.09192v1)

§§3.1–3.3、§4.2–4.4/Tables 2–3。对 LoRA + ToMe 基线，在准备合并的子集上先按 token 和通道调制其特征；不是取消合并或在推理无条件删除所有适配开销。ViT-B/L 的固定压缩率比较与相近吞吐比较不是同一坐标轴。分类任务下的保真和吞吐证据，只支持这套视觉适配设定，不外推解码器 LLM 或语言 token 合并。

### [Texture or Shape Bias in VLMs](https://arxiv.org/html/2403.09193v1)

§§3–5/Figs. 5–6。受控 cue-conflict 图像让轮廓与纹理指向不同类；比较视觉塔分类读出、VLM 读出，以及同图不同文本提问。有些指令可改变更依赖何种 cue，预处理也会移动结果，因此原图、指令和选项解析都是测量条件。视觉塔与 VLM 读出/训练不同，不能唯一归因于某层融合或证明与人类感知同构。

### [Selective Dual-Teacher Knowledge Transfer](https://arxiv.org/html/2403.09296v1)

§3.2/Fig. 2、§4.4–4.5/Tables 1–3。参考图上，原始教师与最近微调教师的特征变化大时提高后者权重，小则偏基础教师以保未见域读出；差异是代理，不是已知域标签。MTIL 逐域与 MCIL 任务未知的读出分别测，训练/参考集覆盖和阶段顺序限制结论。保留两个教师、参考前向及学生训练都计费，不能认定任意旧域不遗忘。

### [Griffon v2](https://arxiv.org/html/2403.09333v1)

§§3.1–3.4、§4.4/Fig. 3。高分辨率视觉编码之后用卷积池化式投影压低语言侧 token 数，并允许图像/框式指代输入。分辨率扫描显示更多视觉输入与语言长度存在折中，但 Fig. 3 的低分辨率组还改了 projector，不能把全差额唯一归给步幅或分辨率；现有小对象及 referring 指标未证所有细节完整保留，也不等生产延迟。

### [Routing in Vision-Language PEFT](https://arxiv.org/html/2403.09377v1)

§3/Fig. 2、§§4–5/Tables 1、4。冻结底座后，把文本、视觉特征映射到同一低秩坐标，在 up-projection 前用加法、逐项乘或跨序列相似性等操作交换信息；未增加可训权重不等零 FLOPs 或跨模态无损。VQAv2/COCO 及另一已多模态预训练底座的效果不同；只支持 PEFT 可以设计跨模态读口，不给所有底座选同一函数。

### [GiT](https://arxiv.org/html/2403.09394v1)

§§3.1–3.2/Figs. 2、4、§4.2/Table 4。caption 仍全局生成；框/实例/稠密标签用位置网格并行开子序列，子序列内部仍 AR，最后解码任务专用结构（如局部小图后上采样）。能共享主干不等没有模板、位置假设或后处理；固定五类基准共同训练的对照没有消掉采样混配与算力差异，不证明通用视觉任务无需专用接口。

### [Eta Inversion](https://arxiv.org/html/2403.09468v1)

§§5–6/Fig. 3/Alg. 1/Table 2。源轨迹提供反演噪声参照；改变不同去噪时刻的 η，掩码进一步决定干预区域。增大重采样强度可增加 prompt 对齐，但结构/背景像源的指标可能变差。PIE-Bench 同时保留 CLIP 与结构/背景指标，掩码来自 cross-attention 并非可靠分割；不能把标题的 optimal 解读为所有编辑器统一最优。

### [Rectifying Demonstration Shortcut](https://arxiv.org/html/2403.09488v1)

§§3–6/Figs. 2、5–6/Table 2。对干扰后的示例文本预测标签先验，从原结果中校准；与空内容、测试域词袋以及实际替换或置换标签的对照分开。27 个分类集、OPT/GPT/Llama2 多个规模下的差异显示部分表面 ICL 可能不在学习新映射。词序打乱仍保留词汇，读出改善既不免新的前向，也不证明模型内部依据或开放式任务泛化。

### [MM1](https://arxiv.org/pdf/2403.09611v1)

§§3.1–3.3/Table 1/Figs. 4–5。多数消融用 1.2B LM，视觉编码器消融用 2.9B；跨 224/336 分辨率与不同视觉 token 预算比较 C-Abstractor、平均池化和 attention 型 connector。该设置下分辨率/视觉 token 差额大于 connector 形式。caption、交错图文、纯文本混合改变 zero-/few-shot 和文本指标的不同切片；与随后 30B 的规模扩张分开。这是局部空结果与训练数据取舍，不证明连接器永远无关，或混合比例换底座仍最优。

### [Video Mamba Suite](https://arxiv.org/html/2403.09626v1)

§§3–4/Table 6 与 §4.3/Tables 8–10。跨模态模块、纯时序块和主干都可以尝试 SSM，证据不是将各类架构合成一条总分。TimeMamba 在特定相同适配下替换时序 attention，与 TimeSformer 的 4 帧训练/更多测试帧、检索和长视频问答对照支持有限适用域；指标随任务和输入采样变动。它不证明所有视频模型能以 SSM 等质量替代 attention，也不是动作条件转移模型。

### [Quiet-STaR](https://arxiv.org/html/2403.09629v1)

§4.2–4.4/Figs. 1、3–4/Alg. 1、§§5–7/Appendix C。每个文本位置的离散思考分支只看已见前缀和自己的思考；teacher forcing 读真实后续 token。Mixing head 混合有、无思考的 logits；对同一位置的多个采样轨迹用后文预测收益相对组基线做 REINFORCE，原实现丢弃负奖励以稳定训练，不能视作无偏估计。Mistral 7B 在 OpenWebMath/C4 有同语料无思考对照，GSM8K/CommonsenseQA 的局部改善与困难 token 更受益是条件结果；训练/服务中反复采样与 forward 都有实成本，非有效推理真值验证。已写入 Ch28「Latent Reasoning」小节首段；段落同时保留原直接预测以及下文连续 latent 分支，实际改动已由非书稿作者对读上述原文及相邻章段。

### [3D-VLA](https://arxiv.org/html/2403.09631v1)

§4.2–4.4、§5/Tables 3–6。三维主干的交互 token 条件化 RGB/点云生成器与动作预测；Open-X 未用于训练的 episode 上评目标图/点云，另在 RLBench、CALVIN 对照动作。所测 held-in 任务/数据域上的终态生成，不等 `s,a → s′` 的可滚动转移动力学；部分动作是开环且对照观察输入不同，不能据此给真实物理反馈和安全边界背书。

### [Transformers Get Stable](https://arxiv.org/html/2403.09635v1)

§3/Tables 1–2、§4.1–4.4/Figs. 1–6、§5.1–5.2/5.6/Tables 4–7、12–13。把 token 相关、dropout 与带 residual 的 attention/FFN 矩递推组合，按子层设初始化方差及分支缩放；Pre-LN/Post-LN 的前反向失稳项不同。理论依赖初始化和矩近似，不能给完整训练中每层 Jacobian、秩与收敛作保证。BERT/GPT 深窄模型随架构还重新搜 LR，不能只归因“加深”。Ch17 已把 Norm Jacobian、残差参数化、宽深比、学习率与监测训练中方差连在同一论证，不以重列一个配方替换。
### [Dynamic Memory Compression](https://arxiv.org/html/2403.09636v1)

§3.1–3.3/Alg. 1、§4、§5/Table 1/Figs. 5–6。每层/头分别以 Q/K 分量学习决策与权重，把新 KV append 或按权重累积到最后一段，非只删低分 token；head 间压缩率异长，padding 会吞内存收益。重用分量不新增参数，但要先恢复训练、再逐步提高压缩并在目标档继续训练；高档使用数十亿以上 token，非免训练开关。Llama 2 7B/13B 可比较同档压缩，70B 原带 GQA，仅另叠 2× DMC，不把两种压缩混为一种。Fig. 5 在 A100 80GB/H100 的 Megatron-LM 路径分列相同 batch 与能装的最大 batch，并明确 3K+1K 的吞吐协议；不把最大 batch 图当等并发、精度或线上 SLO。少数 benchmark 均分接近不证明全任务无损。

### [Large Language Models Cannot Self-Correct Reasoning Yet v2](https://arxiv.org/html/2310.01798v2)

相对 v1，v2 §3.1/§3.3/Tables 4–6 新增 GPT-4-1106-preview 与 Llama-2-70B-chat、不同反馈模板的结果；早期 GPT-3.5/4 的 oracle 比较不作为本窗新发现。最多两轮，部分集抽样 200（HotpotQA 100），将本来正确改错与本来错改对分开；不同提示有局部改善，但不能保证只有模型自己的反馈就稳定纠错。冷静收窄为无额外可信反馈、指定任务及协议下的反例，不否定外部工具或有 verifier 的搜索。

### [Think before you speak: Training Language Models With Pause Tokens v2](https://arxiv.org/html/2310.02226v2)

v1 已有插入/训练 pause、同符号个数与位置消融；只采用 v2 Appendix I.1–I.2 的新算术视角。固定占位符可以随已知前缀同次 forward 处理，不须像采样出的思考逐 token 决策；但额外位置仍付 attention/FFN/KV 费用。与增加层数或 head 的操作量理论比较只在参数、形状假设下成立，不能拿 SQuAD 的单模型提高或 FLOP 算例说等资源实训的替代模型必差，也没有可移植的墙钟/尾延迟实测承诺。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 本窗外部保留：DeepSeek、Moonshot、Z.ai、百度 ERNIE、MiniMax 的现存历史入口没有可复算的 2024-03-15 日期覆盖；Seed 官方 API 的论文实际 47/52，博客 2/31。缺漏不能充当无命中或 Books 依据；取到可过滤的本窗官方历史目录/签名快照、完整可日期化的 Seed 清单，或具体具名原件后，只重开该条 §2 与命中家族。
- 授权边界：腾讯混元及指定 OpenReview 条目按暂停要求未查，不作覆盖断言；只在用户明确恢复授权时重开相应来源，不从其他路径侧补。
- 窗外不阻塞本窗：[Cyclic Data Parallelism](https://hal.science/hal-04500345v1) 的 HAL v1 原正文已于 03-13 可见，03-15 是 arXiv 同族公开；保留日期及证据比对依据，不迁移任何既有候选。若需要补归属，只定点看报告日 03-14 原窗。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

独立核对三组原榜终点、主题范围及 27 个家族的日期、准入、证据与处置；抽查 Cyclic DP 在先 HAL 正文、领域应用和替换版。Bifurcated Attention 只给理想 KV 读量，不是实测物理读次数；Self-Correct 与 Pause Tokens 只记真实新增条件／算例。Quiet-STaR 的真实 Ch28 写入由非写入者 `mar16` 对照 exact-v1 的离散轨迹、后文反馈及上下文后通过。V3 单份和修改范围内空白检查通过；未运行原实现、复现实验或验证生产 SLO。
