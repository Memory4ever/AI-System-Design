# Daily Research — 2024-08-31

**规范：** V3
**窗口：** 2024-08-30 ～ 2024-08-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:57:00+08:00

## 1. 结论

- 合成训练数据的教师选型取决于匹配的是**样本条数**还是**生成预算**。在可核最终答案的数学实验中，便宜教师可以通过更多尝试补足覆盖，即使过程误标更多；同题多解不增加独立题数，且生成 FLOPs 估算不是整条管线成本。已把这个比较写入 Ch27。
- 合成样本也不只用于增加正样本。SIMS 用其训练辅助扩散 score，在采样时减去该参照相对于基座的分量：特定递归增广下可减缓退化，但对污染比例、强度与辅助训练预算敏感。已写入 Ch24，与加强外部条件的 CFG 分开。
- 视觉计算与状态可以分别预算：VideoLLM-MoD 让未选视觉位置只在某些层绕过，WavTokenizer 减少的是每秒/每帧 codec 位置；GEAR 的 2-bit 修订则表明即使缓存大小相近，量化残差与所测任务仍会改变结果。

本窗审阅 27 个材料家族：20 个首发、7 个实质修订；均完成对应证据深度，两个实际 Books 改动已分开验证。原榜条数不是候选池规模。暂停对象不作为证据；历史目录补检的覆盖限制见 §5。

## 2. 来源覆盖

原件、主题范围、停止点及代表性排除见[当日发现记录](../_sources/daily-20240831/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[新闻 RSS](https://openai.com/news/rss.xml) 与官方域 8 月末模型、评估/安全结果；核 NIST 8 月 29 日合作公告 | 已检查 | 未发现当窗技术新增；不由现目录推断全部历史 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与官方域 8 月末 Claude、解释性、安全评估；NIST 合作同一事件 | 受阻 | 未发现当窗技术新增，未恢复完整旧日研究目录 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)、[Google Research 2024](https://research.google/pubs/?category=2024) 与当日论文署名交叉 | 受阻 | 录入合成采样、micro-batch clipping；当日机构论文目录不完整 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 及 [Blog 第 10 页](https://ai.meta.com/blog/?page=10)，8 月 28 日至 9 月 18 日邻界；原榜的 FAIR 署名 | 受阻 | 录入 iGSM 纠错、WavTokenizer；FAIR 当日目录不完整，Llama 下载量不是机制 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 与 [Qwen2-VL 公告](https://qwenlm.github.io/blog/qwen2-vl/) 8 月 29 日 | 已检查 | 无当窗新事件；不把前日发布移入本日 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[官方变更日志](https://api-docs.deepseek.com/updates/) 8 月末模型/推理，定点 [9 月 5 日 V2.5](https://api-docs.deepseek.com/news/news0905/) | 已检查 | 无当窗入选；以官方日期为准 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[MoonshotAI](https://github.com/MoonshotAI)，定点 [Mooncake](https://arxiv.org/abs/2407.00079) 的版本史及 8 月末公开工程线索 | 受阻 | 未见当窗新机制；未恢复同日旧公告目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停该来源及不可分离材料，不访问入口、不重找等价材料 | 受阻 | 按授权暂停，不纳入覆盖或候选；仅在用户重启后定点恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[作者仓库公告](https://github.com/zai-org/CogVLM2#news)与当日榜 | 受阻 | CogVLM2 正式稿入选、不重列较早权重；没有完整研究目录截面 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[组织仓库](https://github.com/ByteDance-Seed)，按 2024 公开日定点检索；[官方接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)核 0/20/40 | 受阻 | 终页显示 `has_more=false`，但本次无条目载荷、总数仍为 52；不作当日零命中结论 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)，8 月末技术稿与工程发布切片 | 受阻 | 定点未见当窗入选；当前目录覆盖有限 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[MiMo-7B 官方仓库](https://github.com/XiaomiMiMo/MiMo)；该研究系列公开起点为 2025 年 4 月 | 不适用 | 2024-08-30 尚无此研究来源 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[项目](https://github.com/MiniMax-AI)、[Agent Blog](https://agent.minimax.io/docs/techblog) 的日期定点；[Video-01 官方发布](https://www.minimax.io/news/Video-01)为 8 月 31 日 | 受阻 | 不将后一天发布倒入本窗；早期 Blog 恢复有限 |
| SRC-ARXIV | [08-30 官方 CS 原榜回放](https://web.archive.org/web/20240830021402id_/https://arxiv.org/list/cs/new)：New 333、Cross 55、Replacement 198 均到末项；限定 ROADMAP 主题并去重；原稿和现行版本说明见发现记录 | 已检查 | 不宣称全部学科或发布渠道无遗漏 |
| 表外：[ISCA Archive](https://www.isca-archive.org/interspeech_2024/mittal24_interspeech.html) | SALSA 定点核首公开；[Crossref 出版记录](https://api.crossref.org/works/10.21437/Interspeech.2024-2499)标 9 月 1 日 | 已检查 | 会刊不作更早日期依据；只收当日 arXiv 事件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Smaller, Weaker, Yet Better](https://arxiv.org/html/2408.16737v1) | 2024-08-30 | 同生成预算下采样次数可反转合成教师选择；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#先从把互联网都抓下来开始) |
| [Self-Improving Diffusion Models with Synthetic Data](https://arxiv.org/html/2408.16333v1) | 2024-08-30 | 自产样本用于辅助 score 差分而非同权正样本；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) |
| [Physics of Language Models Part 2.2](https://arxiv.org/html/2408.16293v1) | 2024-08-30 | 同训练 token 的合成任务上，直接教复原轨迹优于仅教完美轨迹；3 + 2 + 2 = 7 | 深入完成 | 仅报告：限 iGSM 与该 pretrain/LoRA 对照 |
| [A Score-Based Density Formula](https://arxiv.org/html/2408.16765v1) | 2024-08-30 | 正时刻密度差与沿前向轨迹的 score 残差关联，解释 DDPM 权重但不保有限网格；2 + 2 + 3 = 7 | 深入完成 | 仅报告：理想极限支持、有限离散误差未闭 |
| [VideoLLM-MoD](https://arxiv.org/html/2408.16730v1) | 2024-08-30 | 视频位置只选择性绕层，保留后续重新消费的机会；2 + 2 + 2 = 6 | 标准完成 | 仅报告：架构与视频重载工作点 |
| [Entropic Distribution Matching](https://arxiv.org/html/2408.16673v1) | 2024-08-30 | 改 SFT 分布匹配而非事后调采样，分离多样性与长尾噪声；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限单基础模型与评价协议 |
| [Mini-Omni](https://arxiv.org/html/2408.16725v1) | 2024-08-30 | 文本先行、音频 codebook 错位并行并尽早输出音频；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练配置与演示未验证生产时限 |
| [WavTokenizer](https://arxiv.org/html/2408.16532v1) | 2024-08-30 | 同时改变声学量化深度与时间码率，在低 token/s 保留特定重建能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重建指标不是语义或实时性保证 |
| [CogVLM2](https://arxiv.org/html/2408.16500v1) | 2024-08-30 | 首份正文给出时间戳输入与时间区间监督，不重复计旧权重发布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时间定位的组件差额未单独隔离 |
| [Jina-ColBERT-v2](https://arxiv.org/html/2408.16672v1) | 2024-08-30 | 多投影头可分别配置 token 向量库宽度与检索质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：向量 payload 非全索引体积 |
| [3D Reconstruction with Spatial Memory](https://arxiv.org/html/2408.16061v1) | 2024-08-30 | 在线持久几何记忆替代批量 pairwise 坐标对齐，仍可能累积漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观测融合不是动作条件世界转移 |
| [EPO](https://arxiv.org/html/2408.16090v1) | 2024-08-30 | 层级策略之外，环境观察/交互反馈改变偏好训练数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ALFRED/BabyAI 模拟标签和动作集 |
| [EMP](https://arxiv.org/html/2408.16031v1) | 2024-08-30 | 动态数据剪枝把历史重复曝光与当前难度分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：高剪枝率/小模型的局部结果 |
| [Revisit Micro-batch Clipping](https://arxiv.org/html/2408.16204v1) | 2024-08-30 | 用渐近收敛系数和常量偏差解释分组大小非单调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件假设与实测任务边界 |
| [The Unreasonable Ineffectiveness of Nucleus Sampling](https://arxiv.org/html/2408.16345v1) | 2024-08-30 | 解码多样性不等于训练数据泄漏缓解，观察近似复现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型防御性评估，不保留复现方法 |
| [Law of Vision Representation](https://arxiv.org/html/2408.16357v1) | 2024-08-30 | 对齐/对应性代理减少需实际微调的视觉配置数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：经验筛选器不是跨模型定律 |
| [SALSA](https://arxiv.org/html/2408.16542v1) | 2024-08-30 | 两个冻结 decoder 通过映射同步、跨 tokenizer 推进；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低资源 ASR 的特定耦合 |
| [Critic-CoT](https://arxiv.org/html/2408.16326v1) | 2024-08-30 | 分开学习后生成、筛选与迭代修订的收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学评价与预算边界 |
| [Gradient Analysis of Rewarding Good and Penalizing Bad](https://arxiv.org/html/2408.16751v1) | 2024-08-30 | 共用 token 的正负梯度可相消，影响偏好目标选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测偏好人口与局部近似 |
| [Reinforcement Learning without Human Feedback](https://arxiv.org/html/2408.16753v1) | 2024-08-30 | 清理格式后普通 MLE 追平，给末端 RL 对照增加必要基线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两套摘要数据的负面证据 |
| [GEAR v3](https://arxiv.org/html/2403.05527v3) | 2024-08-30 | 新 2-bit 配置、KIVI 与残差消融改写质量/容量比较；重要修订，不重复评分 | 深入完成 | 仅报告：负载与缓存约定绑定的结果 |
| [TEncDM v2](https://arxiv.org/html/2402.19097v2) | 2024-08-30 | 新条件任务和长短样本控制重新限定 contextual codec 比较；重要修订，不重复评分 | 深入完成 | 仅报告：长度混杂与任务特异对照 |
| [Manipulate-Anything v3](https://arxiv.org/html/2406.18915v3) | 2024-08-30 | 新多视角可见性与失败分解修正示教评估边界；重要修订，不重复评分 | 深入完成 | 仅报告：限定模拟/受控任务，不导入执行方法 |
| [Gradient Descent Fails to Learn High-frequency Functions v2](https://arxiv.org/html/2310.12660v2) | 2024-08-30 | 新特定位实验和梯度方差推导补强 oracle 适用边界；重要修订，不重复评分 | 深入完成 | 仅报告：近似 oracle 受限结论 |
| [Sparse-Tuning v2](https://arxiv.org/html/2405.14700v2) | 2024-08-30 | 新 Pyra 对照补了 token sparsification 与既有 PEFT 的比较；重要修订，不重复评分 | 深入完成 | 仅报告：有限 ViT 负载，参数与 token 费用不同 |
| [LRP4RAG v2](https://arxiv.org/html/2408.15533v2) | 2024-08-30 | 新重采样敏感性及阈值全量结果限定后验信号；重要修订，不重复评分 | 深入完成 | 仅报告：评分不构成语义或安全证明 |
| [Erasing Concepts v2](https://arxiv.org/html/2405.07288v2) | 2024-08-30 | 新识别率与非目标保留检查补全去概念验收；重要修订，不重复评分 | 深入完成 | 仅报告：只采用防御性评估边界 |

## 4. 证据与知识整合

### [Smaller, Weaker, Yet Better](https://arxiv.org/html/2408.16737v1)

§3 Eq.1、§4、§5.1–5.3 的 Fig.3–9、附录 F：用约 `2P FLOPs/token` 与相近平均输出长度，把 Gemma 2 9B:27B 的每题尝试配成 3:1（高预算 30:10），再给 7B/9B/27B 学习者用同量级步骤微调；并核等条数对照。MATH 低预算下，作者报告 9B 源覆盖和多样性相对多 11% 和 86%，也有更高过程假阳性；人抽样每模型 50 条，另用 Gemini 检查抽样 500 条，不把中间推理判断当真值。等条数小模型较差，高预算 GSM8K 部分条件打平；Fig.9 单路保留与低覆盖消融仍改变数据构成。§6 的 Flash/Pro 是按价格估算，不是 FLOPs 证明，也不证明总成本或小教师普胜。实际整合在 [Ch27 采集段](../../../../books/part-04-training-system/27-data.md#先从把互联网都抓下来开始)（SF-2024-ARXIV-2408-16737），连接独立问题与同题多解的既有分账。

### [Self-Improving Diffusion Models with Synthetic Data](https://arxiv.org/html/2408.16333v1)

§3 Eq.5、Alg.1、§4.2 Fig.4–5、Appendix A：辅助模型从基座出发，仅用其自产样本微调；引导写成 `s_base + ω(s_base − s_aux)`，两者一致时没有纠偏。1000 次二维高斯试验各延续 100 代，较高污染下只能减缓；CIFAR-10/FFHQ-64 的污染对照止于第二代并在已试 `ω` 与辅助预算中选优。普通 SIMS 每步需两支 score，NFE 约加倍；共享计算或只在某段启用是另一个质量—成本工作点，非无损墙时结论。首代真实基座与后续混合基座已分别写入 [Ch24 DDPM 引导段](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标)（SF-2024-ARXIV-2408-16333），不宣称消灭递归退化或复用到语言模型。

### [Physics of Language Models Part 2.2](https://arxiv.org/html/2408.16293v1)

§3–6/Fig.4、7、8、App.D：在 GPT2 结构的小型 iGSM 实验中，把局部不可执行步骤和显式回退接入原 AR 轨迹。训练 token、步数、batch 与学习率一致，含纠错轨迹组见到的题反而更少；文中一项 iGSM-med 23 操作切片由约 78% 到 94%，Fig.4 取 beam 1/4 较优，报告也显示 beam 1 仍有收益，但不能把该幅度当成严格同推理 token 对照。错误 token 不一定需 mask；弱错误、漏步骤和低 rank LoRA 是有效反侧；充足全参继续训练能学习，不支持「所有微调都不能纠错」。与 Part 2.1 共用合成题设置，但这里新增错误状态转移对照，不以同系列文本重叠判重复。项目启示限可控依赖题上教模型如何离开错误前缀；未作为开放语料预训练处方写入 [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。

### [A Score-Based Density Formula](https://arxiv.org/html/2408.16765v1)

§3.1 Theorem 1/Props.1–2、§3.2、§4.1、§5 条件期望与附录 D.1：在规定的高斯前向扩散正时刻，marginal log density 的差对给定 `X_0` 取期望，可写成 score 与条件残差的平方积分加确定项。这不是条件熵；到端点要另加条件，初始无密度时只能用正时刻平滑量。移到离散 DDPM 需细化网格、控制首尾项、指定反向方差并假定人口级最优噪声预测；§6 明列离散误差分析与实用改权重不在结论内。不采用 §3.2 行内缩放替代 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已有 `-E[epsilon|x_t]/sqrt(noise variance)` 接口，也不以式 (4.7) 授权有限步实作保证。

### [VideoLLM-MoD](https://arxiv.org/html/2408.16730v1)

§3.2–3.3、§4.1–4.3/Fig.4/Tables 1–3：隔层 LayerExpert 按帧选 top-k，语言位置都参加，未选视觉位置在该层只走残差，可能被后层再次读到；不是先把输入视觉位置删掉，也不保证未选项在本层有同样的 KV。SigLIP/8B Llama 3，600 帧×10 视觉位置配置在一张 A100 上估算约 0.6× FLOPs；训练用 8 张 A100，计时和显存图是所测配置，不是请求 SLO。比 CLS-only 与永久早退的证据集中在在线 Ego4D，保留比率、层序与任务仍改变取舍。

### [Entropic Distribution Matching](https://arxiv.org/html/2408.16673v1)

§4.1–4.2、§5 Tables 1–2/Figs.2–4、Appendices C–E：GEM 以逆向 KL 加熵正则为动机，在离散词表用近似梯度和标签平滑目标，不等于直接优化真实序列分布。Llama-3-8B、A800-80GB/ZeRO-2、global batch 128；UltraFeedback 与领域数据分开，比较 CE、CE+entropy 等。多样性及部分 best-of-n/majority 指标改善而需额外生成，CE+entropy 也可只抬无意义长尾；可比较口径是同生成协议、同 verifier，未披的服务精度/并发/SLO 不推断。[Ch29](../../../../books/part-04-training-system/29-sft.md) 不改默认路径。

### [Mini-Omni](https://arxiv.org/html/2408.16725v1)

§3.1–3.3/Fig.2、§4.2–4.4/Table 2：使用 Whisper-small 编码、Qwen2-0.5B 主体与 SNAC；文本先行，错位排布多个音频码本，批并行让文本分支供流式音频分支使用。训练为八张 A100、全局 batch 192（作者配置）；ASR 主要与所用语音基座比较，口语回答定性样例不能代替端到端语义、首包与切断能力。论文证模型可逐段出声，不证明比上线级级联更快、完全双工或推理总费更低。

### [WavTokenizer](https://arxiv.org/html/2408.16532v1)

§3.1–3.4、§4.2–4.5/Fig.1/消融：对 24 kHz 信号按比率下采样，用单码本层达到 75 或 40 token/s；扩码本、上下文和 decoder/对抗训练共同维持重建，不能把节省全归一个组件。DAC 多量化器比较说明时间帧率与每帧代码数是两个账本；UTMOS 是听感代理，生成消费者另有实验，不能推出语义无损或完整语音系统时限。原榜跨列附注指向 [SemantiCodec](https://arxiv.org/abs/2402.12208)；两者共享声学 codec 领域，WavTokenizer 的单层低码率机制并非前者两级语义/声学构造。

### [CogVLM2](https://arxiv.org/html/2408.16500v1)

§2.1、§3.1、§4.1–4.2、§5.2/App.：视频分支保留逐帧时间提示并从视频片段自动造时间定位监督，处理 24 帧且额外做 2×2 卷积压视觉特征；不是仅将高分辨率图像模型重复调用。MVBench、长视频和定位协议分开；作者对照同时改变模型、数据和预训练，不把收益全归时间戳，也不推训练/服务成本。作者仓库较早模型 release 与 8 月 30 日首次工程正文分账。

### [Jina-ColBERT-v2](https://arxiv.org/html/2408.16672v1)

§4.2 Fig.1、§7 Tables 1–4、§8：多投影头并训，索引与 query 切相同维度。BEIR 中 128→64 的 nDCG@10 约少 0.01，向量维度减半；把同一向量直接截断的共享权重方案不保性能，且部分英文对照仍输单语模型。索引固定开销、量化、候选数及检索时延需另测，未把维度的 50% 当整库字节或 QPS；[作者模型页](https://jina.ai/en-US/models/jina-colbert-v2/)将 8 月 30 日论文和 8 月 31 日模型 release 分列。

### [3D Reconstruction with Spatial Memory](https://arxiv.org/html/2408.16061v1)

§3.2、§4.1–4.4/Tables 1–3、Fig.7：当前帧查询稠密近期状态与稀疏长期状态，在共同坐标系直接回归点云，替代 DUSt3R 成对局部结果的离线全局对齐；移除长期库只读最近五帧，漂移加快。224×224、单 RTX 4090 24GB 的计时是作者局部工作点；原分辨率下 DUSt3R 可能获益，在线无全局优化在 Office-09 漂移，尺度对齐亦用于评测。不是物理状态真值或世界模型 rollout。

### [EPO](https://arxiv.org/html/2408.16090v1)

§3.3–3.4、§5.2–5.3/Tables 2–4、Limitations：在层级分工不变时，把标注模拟反馈（视觉、交互）训成 reward model，再给无监督交互构造偏好样本；与只在 SFT 输入附反馈及确定程序分别比较。Table 4 的增强数据条件下，二类反馈并用优于只用视觉；仍会依赖模拟器界定的动作、对象和可读反馈，不能外推真实机器人或证明 reward 是环境真值。成本包含轨迹采集与标注模型。

### [EMP](https://arxiv.org/html/2408.16031v1)

§3.2–3.4、§4/Table 4/Fig.8：仅按 loss 选难样会使曝光次数接近，极端剪枝时关键样本各看得太少；EMP 补在训练动态中表征已学样本的 memory 项，不将它当外部长期存储。SimCLR/ResNet50/CIFAR100 在 70% 剪枝的后续 fine-tuning 准确率为 48.21±0.47，InfoBatch 46.01，无剪枝 56.92±0.44；某些高剪枝收益不等达到满数据质量。退火、记录打分和额外成本及噪声标签条件均不可忽略；GLUE BERT 微调不证明 LLM 预训练同比提速。

### [Revisit Micro-batch Clipping](https://arxiv.org/html/2408.16204v1)

§4 Assumptions/Theorems、§5.2 Table 2、§5.3/§6：在梯度估计对称无偏、有界方差的正常样本与假设阻滞分量下，分组裁剪可改善渐近系数但留下常量偏差；大小不是越小越好。LibriSpeech 20K 步三个运行中 micro-batch 4 最优，1/512 反退，选择 checkpoint 用 test-other，不把代理 `ĉ` 与理论 bias 视为独立证实或通用调参规则。T5/ViT 局部结果与混合域不平衡的失效分别保留；不用它证明隐私保障或所有训练均加速。

### [The Unreasonable Ineffectiveness of Nucleus Sampling](https://arxiv.org/html/2408.16345v1)

§3–4/Fig.1 与限制：在重复量可控语料上微调两种 GPT-Neo，较大 nucleus 仅适度降低逐字复现，放宽相似度仍见近似复现；与仅观察 exact match 不同。范围限定作者两种模型、数据及聚合指标，不保留复现流程、样品或访问策略；不把 top-p 提高视为隐私控制，应用方仍需数据去重和独立防泄评估。

### [Law of Vision Representation](https://arxiv.org/html/2408.16357v1)

§3–4/Fig.1/Table 1、§5–7：将跨模态对齐与表示对应性合做 AC 代理，先评分选编码/分辨率组合，再训练少数 MLLM。13 个代表设置、8 个 benchmark 的相关性及约 90% Recall@3 条件下平均约 3.88 次微调是作者所测，不是新域因果或可靠筛掉全部候选；99.7% 是对应搜索口径估算，仍要计评分、对齐模型和真实 held-out 微调结果。

### [SALSA](https://arxiv.org/html/2408.16542v1)

§3/Fig.1、§4–5/Tables 1–3：冻结 Whisper 与 LLaMA2，由 ASR 最后 decoder state 投影接到 LLM；LLM 产生的字符片段能在 ASR 词表成立后才推进状态，故同步是逻辑同步而非一 token 对一 token。FLEURS 八个低资源语言选取两类模型有互补空间的语种，部分 WER 改善不适用于所有语言；投影数与位置消融可比较，未形成统一部署硬件/并发时限。ISCA 同一正文出版在 9 月 1 日，算本窗 arXiv 首发。

### [Critic-CoT](https://arxiv.org/html/2408.16326v1)

§3.1–3.3、§4.2–4.4/Tables 1–6：用重点在首错误步骤的批评与局部修正训练 critic，分开报告直接生成、迭代修复、多候选过滤。GSM8K 直接生成从 89.6→91.7%，迭代至 93.3%；MATH 的迭代额外收益远小于直接微调提升，按终答案筛的训练对未证明每一步解释正确。额外 token/轮次不可和 top-1 直接并账，域外有退步，不等不需外部 verifier。

### [Gradient Analysis of Rewarding Good and Penalizing Bad](https://arxiv.org/html/2408.16751v1)

§4–5、§6.2–6.5/Figs.3–6/Table 1：区分同位置同 token 与不同 token，梯度相近时正负权重会互抵；ExMATE、DPO、UL 的梯度行为依正负上下文与偏好人口而变。CausalDialogue 的相近上下文与 HH-RLHF/Pythia 的较大差异不是同任务复验。ExMATE+DPO 的部分增益有 GPT-4 与少量人类核验，不能分离全训练调参与评价偏好，故不改 DPO 默认。

### [Reinforcement Learning without Human Feedback](https://arxiv.org/html/2408.16753v1)

§3.2–3.4、§4.3/Tables 1–2、§5：4-bit GPTQ Llama2-7B-Chat 加 LoRA 的摘要比较中，RL 比原始 MLE 输出更干净；对 MLE 轻量后处理去掉输出格式前缀，BLEURT/长度调整 ROUGE 的差距可弥合，说明受测收益不能唯一归因给内容学习。任务仅摘要，自动评价也不保证事实性；在比较 PPO/RL 或轻量 SFT 时先核输出协议与完整 reward/rollout 费用。

### [GEAR v3](https://arxiv.org/html/2403.05527v3)

对照[v2](https://arxiv.org/html/2403.05527v2)，v3 §3–4/Tables 1–2/Figs.3–4/App.12 明确了以 KIVI 为 2-bit 基础，再用稀疏离群值与低秩残差补误差，并测试只加低秩或只保离群值。Llama3-8B CoT 平均 47.83（FP16 48.69、KIVI 28.82），较简单任务的 KIVI 已可接近原配置。同为「2 bit」不是同总字节：残差、尺度与未压缩 buffer 均算；V100 16 GB/Llama2-7B/1000 入 500 出的最大 batch 比较不能作为固定 batch 或线上延迟倍率。该差额有意义，但不改 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的高精度回退及同负载验收门槛。

### [TEncDM v2](https://arxiv.org/html/2402.19097v2)

对照[v1](https://arxiv.org/html/2402.19097v1)，v2 §§5–8/Tables 1–4、App.G/Table 7 说明在 contextual encoder latent 上做文本扩散、由 decoder 消费，并新增 Wiki-Auto 条件任务。RoBERTa 的 MAUVE 受比较文本长度分布影响，固定截断后上升；这不是 RoBERTa 无条件胜出，也不能把截成 40 tokens 的实验替代原任务质量。§9 限英文和受测文本长度；训练约 4 A100，tokenizer/decoder 与扩散调度的完整费用不省。

### [Manipulate-Anything v3](https://arxiv.org/html/2406.18915v3)

对照[v2](https://arxiv.org/html/2406.18915v2)，v3 §3.2/§4.1–4.5/Tables 1–3/Fig.6 新分离了观测视角与任务失败，将模拟/受控实体任务从 12/5 扩到 14/7；闭环失败仍包括不可见与判断错误，示教相似也不能代替独立验收。只保留该观测—验证边界，未采用现场执行、物理操作细节或把受控测试写成一般自主性/安全证据。

### [Gradient Descent Fails to Learn High-frequency Functions v2](https://arxiv.org/html/2310.12660v2)

对照[v1](https://arxiv.org/html/2310.12660v1)，v2 §3.1/Figs.5–6、§§5–6/Theorems 13、17–18 增补同一网络预测多个模乘输出 bit 的不同难度及受限的梯度集中结果。对随机目标/输入分布、近似梯度 oracle 的可区分性只能约束给定的梯度信号；不同目标位、输入编码、优化器和精度改变边界。保留三层观察结果，不写成现代网络算术不能学习。

### [Sparse-Tuning v2](https://arxiv.org/html/2405.14700v2)

对照[v1](https://arxiv.org/html/2405.14700v1)，v2 §§3–4/Tables 1–3、7 增补 Pyra 对照；不把原 dense adapter 与 token 合并再当新机制。冻结 ViT-B/16、只训练适配器并在训练/推理减位置，和仅减可训练权重的比较需要分列；图像与视频、不同保留率的结果不统一，CLS attention 不是语义真值，不能把单模型 FLOPs 减少当端到端收益。

### [LRP4RAG v2](https://arxiv.org/html/2408.15533v2)

对照[v1](https://arxiv.org/html/2408.15533v1)，v2 §§3.2–4.4/Tables 1–3、Appendix Tables 4–5 新公开了切片与完整敏感性证据。响应/提示相关性矩阵再重采样分类，长度太短丢特征、也非越长越好；RAGTruth 的 Llama-2 多配置证实有这种阈值依赖，较高 recall 同时可能有较低 precision。反传要求内部访问，分类器另付成本；它是筛查代理，不是逐 claim 证据归因或事实裁决。

### [Erasing Concepts v2](https://arxiv.org/html/2405.07288v2)

对照[v1](https://arxiv.org/html/2405.07288v1)，v2 §4/App.D.4 Tables 8–9 补对概念移除与无关概念保留的量化检查；只采用常见图像类别的防御侧评价。分类识别下降不等模型概念消失，分类器错误与跨提示、表达和生成条件均可变化；另看保留类避免把一般质量破坏算作成功。未纳入规避、触发或生成不当内容的方法。

除文内明确列出的配置，训练或服务精度、请求并发、SLO、完整墙钟/多种子置信度不作为已披露项外推；未验证原始代码、训练复现或实际部署。离线语义/基准研究没有在线 SLO 的直接测量。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。
- §2 所列机构历史日档未能完整恢复；Seed 特别存在末页结束标记、声明计数和是否返回条目不一致。若获得能解释差额的原始分页、带日期的当日历史目录或有首公开日期证据的具名作者原件，只重开 [发现记录对应来源](../_sources/daily-20240831/DISCOVERY.md#每日机构入口)与受影响事件。暂停的 Hunyuan 与指定 OpenReview 家族只在用户恢复授权后重开；不以替代来源恢复。AI for Science 不在当前阶段范围。

窗外：MiniMax Video-01 官方公开日为 2024-08-31，Jina-ColBERT-v2 作者产品页的 release 亦为 2024-08-31；该日不属于本历史日报范围，不迁入、不新增其他日报。

## 6. 复核

复核者：`root`（未撰写该日报的独立复核角色）
结论：通过

确认 14 个每日来源、SALSA 定点会刊与 27 个家族，逐项对照本窗原榜的 19 个 New、1 个 Cross、7 个 Replacement 及证据段。用 arXiv 公告下界、精确 DOI 登记和原榜交叉核定 WavTokenizer 日期；Jina 与 CogVLM2 的论文日期不替换工件日期。复核各项新结论及修订反侧，核对 GEAR 的不同批量、稀疏训练的不同预算和退化定理只改等价表示的排除。对范围外应用、重复与无新增证据版本作分层抽核，并确认当窗撤回版本不入选。实际写后检查 Ch27 的预算/数据质量边界和 Ch24 的 score 差分、两处邻段与唯一 owner；不以这些写后检查替代整日复核。V3 格式与一致性校验通过。
