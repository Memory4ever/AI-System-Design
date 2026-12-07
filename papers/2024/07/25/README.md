# Daily Research — 2024-07-25

**规范：** V3
**窗口：** 2024-07-24 ～ 2024-07-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:49:57+08:00

## 1. 结论

规则奖励可以与通用偏好分开拟合，再一起向 PPO 提供总分；排对一对回答与实际改变策略是两关。这个差异已写入 Ch31。RazorAttention、MsT、GSD 分别改变 KV 保留、训练临时张量、draft 子树三个环节的成本，不能交换倍数或合称无损加速。注意力秩、深度剪枝及 Task Haystack 则提示：更多头、可填满的窗口或接近的总分都不足以证明原功能保持，必须直接测要保留的操作。

按唯一材料家族计 36 项（28 个新事件、8 个重要修订），均有原件审阅与 Books 处置；RBR 已落盘 1 处，其他 35 项保留局部证据，不写入书稿。通过独立日级复核；§5 所列外部保留项不计通过，不据此断言完整召回。

## 2. 来源覆盖

查询、停止点、事件去重和原榜依据见[发现记录](../_sources/daily-20240725/DISCOVERY.md)。没有扫描 Weekly 组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 07-18→25 的模型/训练切片，07-24 09:00 GMT RBR 正文。 | 已检查 | 07-25 SearchGPT 窗外。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及官方域内限当窗的模型、Agent、对齐、解释性和可靠性，核 [07-31 月更](https://www.anthropic.com/research/circuits-updates-july-2024)。 | 已检查 | 所查切片无当窗线索。 |
| SRC-GOOGLE-AI | [DeepMind 目录页 4](https://deepmind.google/research/publications/page/4/) 07-21→30、[Google Research 7 月 Blog](https://research.google/blog/2024/07/) 07-22→25；同域定日补检模型/训练/多模态。 | 已检查 | 未见当窗新正文，不把会期目录转为发布日。 |
| SRC-META-AI | [Publications 切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)、[Llama 3.1 作者发布](https://ai.meta.com/blog/meta-llama-3-1/)、[X-CLR 原条目](https://ai.meta.com/research/publications/x-sample-contrastive-loss-improving-contrastive-learning-with-sample-similarity-graphs/)。 | 受阻 | Llama 07-23；缺 X-CLR 当日公开正文证据（§5）。 |
| SRC-QWEN | [官方 Feed](https://qwenlm.github.io/blog/index.xml) 的 item/pubDate 06→08 月相邻记录，按北京时间取 07-24；[Qwen2 版本史](https://arxiv.org/abs/2407.10671)定点核。 | 已检查 | 所查切片无当窗事件。 |
| SRC-DEEPSEEK | [API 日志](https://api-docs.deepseek.com/updates/#date-2024-07-24)、[原家族报告](https://arxiv.org/abs/2406.11931v1)和 [0724 artifact 记录](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Instruct-0724/commits/main)。 | 已检查 | 07-24 API 换型号，无可判定机制或契约；09-05 上传不能回填。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog) 07-10→31、[作者组织](https://github.com/MoonshotAI)和 [Mooncake](https://arxiv.org/abs/2407.00079)版本史。 | 已检查 | 已查切片无当窗线索；不把现 Blog 当完备旧档。 |
| SRC-TENCENT-HUNYUAN | 整源及不可分割相关材料按用户要求暂停，未访问。 | 受阻 | 授权边界（§5）。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[release notes](https://docs.z.ai/release-notes/new-released)、[作者组织](https://github.com/THUDM)、[GLM-4 版本](https://arxiv.org/abs/2406.12793)、[CodeGeeX4 提交](https://huggingface.co/zai-org/codegeex4-all-9b/commits/main)定点。 | 受阻 | 现行目录不是旧档；具名检查未见原件（§5）。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[作者组织](https://github.com/ByteDance-Seed)与 [2024 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true)英/中文论文 0/20/40、Blog 0/20（中文另查 40）；论文近邻 07-10→29。 | 受阻 | 英论文 47/52 可见，中文论文无数组，英/中文 Blog 各两条（§5）。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[Research 新站](https://ernie.baidu.com/zh/research/)、[作者 Releases](https://github.com/PaddlePaddle/ERNIE/releases)、[千帆日志 7 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年7月) 07-23→25。 | 受阻 | 服务日志不能替代旧技术 Blog（§5）。 |
| SRC-XIAOMI-MIMO | [正式站](https://mimo.xiaomi.com/) 及[首个技术家族](https://arxiv.org/abs/2505.07608v1)属 2025 年。 | 不适用 | 历史窗口尚无此来源。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)/[中](https://www.minimaxi.com/blog) Blog、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与[作者组织](https://github.com/MiniMax-AI)，按模型主题核邻近具名家族。 | 受阻 | 缺目标窗口旧目录或具名原件（§5）。 |
| SRC-ARXIV | [当窗 CS 原榜](https://web.archive.org/web/20240724014336id_/https://arxiv.org/list/cs/new)三段，按 12 个分类的主题、同义词和有关标题查漏；精确版本按 ID 核。 | 已检查 | 非全学科召回。 |
| SRC-OPENREVIEW | 仅核实际触发的 [X-CLR workshop 稿](https://openreview.net/pdf?id=XdMUx9rhl9)、[MsT workshop 稿](https://openreview.net/pdf?id=l2QqHpoA2z)；[ICML 主卷](https://github.com/mlresearch/v235#readme) 07-08 已出，不开会期全扫描。 | 受阻 | X-CLR 缺能定日的公开记录，MsT 匿名送审稿不作更早公开证据；暂停条目未访问。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Improving Model Safety Behavior with Rule-Based Rewards](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards/) | 2024-07-24 | 可组合规则项与 helpful-only RM 同分数拟合并进入 PPO；2 + 2 + 3 = 7 | 深入完成 | 整合：TRAIN-RLHF [Ch31 安全与效用](../../../../books/part-04-training-system/31-rlhf.md#安全与效用冲突先进入标签再进入奖励) |
| [BoRA](https://arxiv.org/html/2407.15857v1) | 2024-07-24 | 层次先验调节共享与分任务低秩适配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单语料 |
| [SmartQuant](https://arxiv.org/html/2407.15866v1) | 2024-07-24 | 把运行期位宽下推至 CXL 权重存储控制器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DRAM 效益来自模拟 |
| [RazorAttention](https://arxiv.org/html/2407.15891v1) | 2024-07-24 | 将 KV 截断从共享 token 规则改为按检索头/组分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体头判定与质量条件 |
| [Mini-Sequence Transformer](https://arxiv.org/html/2407.15892v1) | 2024-07-24 | 切每条序列的 MLP 和 LM head 临时量，不切语义上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定实现与长度 |
| [Test-Time Low Rank Adaptation](https://arxiv.org/html/2407.15913v1) | 2024-07-24 | 单样本加权熵更新视觉注意力 LoRA；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉分类试验 |
| [RMBoost](https://arxiv.org/html/2407.16008v1) | 2024-07-24 | 偏好方向作为第二回答生成条件而非事后标注；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成分布的 RM |
| [Exploring and Addressing Reward Confusion in Offline Preference Learning](https://arxiv.org/html/2407.16025v1) | 2024-07-24 | 伪线索环境区分 reward 拟合和真实回报；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低噪小环境 |
| [Generalizing Teacher Networks](https://arxiv.org/html/2407.16040v1) | 2024-07-24 | 可采样学生架构池作为 teacher 训练条件以摊销；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定视觉学生池 |
| [Fréchet Video Motion Distance](https://arxiv.org/html/2407.16124v1) | 2024-07-24 | 关键点运动分布补充帧外观评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定跟踪器和噪声 |
| [Diffusion Transformer Captures Spatial-Temporal Dependencies](https://arxiv.org/html/2407.16134v1) | 2024-07-24 | 构造 DiT 展开迭代近似高斯过程 score；2 + 1 + 3 = 6 | 标准完成 | 仅报告：协方差条件限定 |
| [Trajectory Diffuser](https://arxiv.org/html/2407.16142v1) | 2024-07-24 | AR 提议替换扩散前段，保留后段轨迹优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线规划预算 |
| [On the Benefits of Rank in Attention Layers](https://arxiv.org/html/2407.16153v1) | 2024-07-24 | 构造任务分离 score rank、头数和深度；2 + 1 + 3 = 6 | 标准完成 | 仅报告：构造分离不是模型配方 |
| [DDK](https://arxiv.org/html/2407.16154v1) | 2024-07-24 | 师生域差距更新蒸馏样本比重并保底；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限域划分 |
| [INF-LLaVA](https://arxiv.org/html/2407.16198v1) | 2024-07-24 | 分出连续细节和场景覆盖两类裁切并互补；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定视觉塔/分辨率 |
| [Graph-Structured Speculative Decoding](https://arxiv.org/html/2407.16207v1) | 2024-07-24 | 重复 n-gram 停止扩展并复用 draft 子树；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定生成/验收 |
| [Do LLMs Know When to NOT Answer?](https://arxiv.org/html/2407.16221v1) | 2024-07-24 | 分开答案是否存在与可答题判断不确定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭多选 |
| [Chameleon: Images Are What You Need For Multimodal Learning Robust To Missing Modalities](https://arxiv.org/html/2407.16243v1) | 2024-07-24 | 把文本渲染为像素以复用通路并测试缺模态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类和排版输入 |
| [DreamDissector](https://arxiv.org/html/2407.16260v1) | 2024-07-24 | 先生成共同场景再拆出独立可编辑对象；2 + 1 + 2 = 5 | 标准完成 | 仅报告：3D 资产无持续 dynamics |
| [A deeper look at depth pruning of LLMs](https://arxiv.org/html/2407.16286v1) | 2024-07-24 | 代理跨任务会改排序，attention/MLP 不应只比层比例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量非服务收益 |
| [PrimeGuard](https://arxiv.org/html/2407.16318v1) | 2024-07-24 | 按规范/不确定程度组织运行期检查与生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型分类非硬控制 |
| [Imperfect Vision Encoders](https://arxiv.org/html/2407.16526v1) | 2024-07-24 | 单独干预视觉/语言侧定位视觉证据瓶颈；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视觉偏移与骨架 |
| [Patched RTC](https://arxiv.org/pdf/2407.16557v1) | 2024-07-24 | 逆向再生成的一致性与 judge 评价可产生不同模型排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一致性不证任务正确 |
| [TLCR](https://arxiv.org/html/2407.16574v1) | 2024-07-24 | 修订对齐拟合带正负逐 token 奖励；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理非因果信用 |
| [Shared Imagination](https://arxiv.org/html/2407.16604v1) | 2024-07-24 | 虚构题也能出现模型共同判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非真实错误相关估计 |
| [Data Mixture Inference](https://arxiv.org/html/2407.16607v1) | 2024-07-24 | BPE 合并序暴露 tokenizer 训练混合比信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非 LM 预训练 |
| [Course-Correction](https://arxiv.org/html/2407.16637v1) | 2024-07-24 | 区别接续不良前缀后纠正与首轮避免暴露；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少量模型的受限评估 |
| [Task Haystack](https://arxiv.org/html/2407.16695v1) | 2024-07-24 | 测长窗口内选对示例后能否执行任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控 ICL |
| [Recurrent Action Transformer with Memory v4](https://arxiv.org/html/2306.09459v4) | 2024-07-24 | 重要修订：可控跨段记忆更新与保持消融；不重复评分 | 深入完成 | 仅报告：有限离线控制环境 |
| [ConvNet vs Transformer, Supervised vs CLIP v3](https://arxiv.org/html/2311.09215v3) | 2024-07-24 | 重要修订：大尺度 CLIP 的形状偏好排序反转；不重复评分 | 深入完成 | 仅报告：配方未完全因果匹配 |
| [MAD-Bench v2](https://arxiv.org/html/2402.13220v2) | 2024-07-24 | 重要修订：新视觉模型/防御对照扩展冲突条件；不重复评分 | 深入完成 | 仅报告：给定冲突测试 |
| [GenCeption v3](https://arxiv.org/html/2402.14973v3) | 2024-07-24 | 重要修订：分离生成器与人工基线的影响；不重复评分 | 深入完成 | 仅报告：小图像子集和 evaluator |
| [Dynamic Memory Compression v2](https://arxiv.org/html/2403.09636v2) | 2024-07-24 | 重要修订：高压缩档与 quality/throughput/latency；不重复评分 | 深入完成 | 仅报告：固定评价与批配置 |
| [How Easily do Irrelevant Inputs Skew the Responses of Large Language Models? v2](https://arxiv.org/html/2404.03302v2) | 2024-07-24 | 重要修订：错误答案与不确定表达分测；不重复评分 | 深入完成 | 仅报告：非置信量表 |
| [Does In-Context Learning Really Learn? v2](https://arxiv.org/pdf/2404.07546v2) | 2024-07-24 | 重要修订：补非正确标签条件下的相似检索反例；不重复评分 | 深入完成 | 仅报告：有标签 oracle 的诊断 |
| [Large Language Models Lack Understanding of Character Composition of Words v3](https://arxiv.org/html/2405.11357v3) | 2024-07-24 | 重要修订：单位与可行操作随书写系统改变；不重复评分 | 深入完成 | 仅报告：提示/文字难度不齐 |

## 4. 证据与知识整合

### [Improving Model Safety Behavior with Rule-Based Rewards](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards/)

2024-07-24 厂商正文与所链 [23 页技术报告](https://cdn.openai.com/rule-based-rewards-for-language-model-safety.pdf#page=4)为方法披露，不以之前的应用或 11 月同族稿改日。§3、§4.2–4.3 固定 grader，以行为命题概率拟合小线性项；排序约束作用在 helpful-only RM 和规则项之和，不重新训练整个通用 RM。Fig.4 在留出回答对测奖励排序，§5/Fig.5 才测 PPO 后良性服从与正确拒答。有限评价支持取舍改善，主观任务与 grader 偏差是 §7.2 边界。[Ch31 落盘段](../../../../books/part-04-training-system/31-rlhf.md#安全与效用冲突先进入标签再进入奖励)补的是双关验证，保留后文非线性分支和按请求路由。修订规则仍要校准、重新优化和回归，不推出部署安全认证。

### [BoRA](https://arxiv.org/html/2407.15857v1)

v1 §§3–6、Tables 1–2、Figs.2–4：各任务的 LoRA 参数围绕共享先验拟合；先验精度为零接近独立适配，极强约束逼近共享参数。Talk of Norway 三位议员文本的 held-out perplexity 在中间强度较好（最优报告 12.82）；较大任务在该实验偏离先验更多。未测未见任务或线上 adapter 切换，只报告共享强度。

### [SmartQuant](https://arxiv.org/html/2407.15866v1)

v1 §III 将位宽下推 bit-plane 物理布局，避免先取完整权重再截位。§IV 把 OPT 在 8×L40 48GB 上的质量对照（FP16、固定与同平均位宽的非均匀分配）和 OPT-30B/WikiText trace 在四通道 DDR5-4800 的 DRAMSim3 分开。后者不测实机 CXL 或端到端收益，还要付预测及布局成本。

### [RazorAttention](https://arxiv.org/html/2407.15891v1)

v1 §§3–4、Tables 1–4、Figs.4–6：检索头保全 KV；其余仅保最近和 sink，并用单聚合 token 近似远端。随机保护及去掉补偿的对照不等价。Llama3-8B-Instruct 以共享 KV 组为单位；组中任一检索头就抬高预算。Qwen1.5 7B/72B 的 LongBench 与长 Llama2 的 Needle 是不同评价；约 3.125× 是长上下文 KV 容量档，不证明逐 token 信息保持、端到端时延或任意 FlashAttention engine 可用。

### [Mini-Sequence Transformer](https://arxiv.org/html/2407.15892v1)

v1 §3 Algs.1–2 切单条序列的 MLP 与 LM-head/loss，保留 attention 全上下文，分段累积梯度，不是多个样本 micro-batch。§§4–5/Figs.3–5 的 A100-80GB 对照分 vanilla、activation recomputation 和 MsT；千步 8K 学习曲线、LongAlpaca 长度比较、最大可容纳长度及吞吐不是一项指标。§4.2 固定 batch 的时间和 TFLOPS 并非同值；短序列较难摊薄重读与 launch。只保留具体可行性证据。

### [Test-Time Low Rank Adaptation](https://arxiv.org/html/2407.15913v1)

v1 §3.2/Fig.3 以单图片的增广一致性加权熵对视觉注意力 LoRA 作一步更新，不调文本。§4/Tables 1–3 在 CLIP ViT-B/16 比较 prompt tuning、跨数据集和 OOD top-1，单列去加权熵。多前向和反传仍付费；低熵也可强化错误预测，不作为在线通用更新。

### [RMBoost](https://arxiv.org/html/2407.16008v1)

v1 方法及 §5 Tables 1–4 先设偏好方向/方面、再生成另一回答。PaLM 2-L 主实验分 real-only、synthetic-only、real+synthetic；另做 Gemini-Nano-1 RM 消融与 GPT-3.5/GPT-4 生成器检查。§6 的批量生成成本、方面列表先验和偏差依然存在；合成设计不意味着真实人评标签正确或 PPO 改善。

### [Exploring and Addressing Reward Confusion in Offline Preference Learning](https://arxiv.org/html/2407.16025v1)

v1 §§3–6/Fig.2/Tables 1–2 在六个 Confusing Minigrid 任务中隔离位置、颜色和额外观测伪线索，再用主动比较和偏好传递拟合奖励。以实际环境回报、每次五 seed、组件消融看有限低噪结果；弱显著性与噪声敏感不容外推真实人评，且不是 LLM 验证。

### [Generalizing Teacher Networks](https://arxiv.org/html/2407.16040v1)

v1 §§3–4、Tables 2–4 用 weight-sharing supernet 采样参考学生，将不同容量的约束纳入同一 teacher 训练。随机和 NAS 选学生分别与 vanilla teacher 或其他 KD 比较。摊销仅对给定视觉学生池；超网构建、搜索及新池的成本未被免除，不能推广到任意 LLM。

### [Fréchet Video Motion Distance](https://arxiv.org/html/2407.16124v1)

v1 §§3–4、Fig.4、Tables 1–3 比较关键点速度/加速度的集合距离。TikTok 舞蹈视频受控时间扰动及有限生成器的人类评价支持它补 FVD 的一部分盲区。跟踪失败、抽帧和运动语义仍有限制，不能作为单视频或整体生成质量保证。

### [Diffusion Transformer Captures Spatial-Temporal Dependencies](https://arxiv.org/html/2407.16134v1)

v1 Lemma 1/Theorems 1–2 与 §6：在高斯过程和协方差衰减/估计条件下，把 score 估计的迭代展开为 Transformer，并给出逼近/估计论证。小维度 128 步的合成实验是对应证据，不证明从真实视频训练自动学到该算法，更不证明物理因果或长程 rollout。

### [Trajectory Diffuser](https://arxiv.org/html/2407.16142v1)

v1 方法、§5 Tables 1–5 先以快 AR 提议序列，再由少步 diffusion 优化。D4RL MuJoCo 单 A100 的动作规划时间、20 planning seeds 的回报、Adroit/Kitchen 及无优化消融分开。劣质提议、重新规划或不同帧预算可改变净收益，非生产实时或真实控制安全证据。

### [On the Benefits of Rank in Attention Layers](https://arxiv.org/html/2407.16153v1)

v1 §§4–7、Theorems 2/4/7、Figs.1–4 用构造近/远邻函数说明单满秩头与单层低秩多头不等价；低误差指数区间、固定误差区间及有界权重的强分离不同。短上下文深度能补部分构造，长上下文必要性仍含猜想。合成训练不决定实际 Transformer 配方。

### [DDK](https://arxiv.org/html/2407.16154v1)

v1 §§3.2–3.4、§4 Tables 1–4 用师生差距动态重采并平滑，给予各域采样保底。Qwen1.5 14B→1.8B、Llama2 13B→TinyLlama1.1B 对照继续预训练及已有 KD，并对蒸馏权重/温度消融。域划分、评估和教师概率另付成本；不支持所有最大差距域都应嘈杂过采。

### [INF-LLaVA](https://arxiv.org/html/2407.16198v1)

v1 §§4.2–4.3、§5.5 Tables 3–4 将连续局部与覆盖全图的交错裁切分别编码，再双向补充特征。分辨率和单向增强消融限定互补关系；异构模型榜并非等训练预算，多视图与 connector 也有成本。未证通用最大图像能力或 serving 效率。

### [Graph-Structured Speculative Decoding](https://arxiv.org/html/2407.16207v1)

v1 §§4–7、Tables 1–3、Apps.A/C–E：末尾重复 n-gram 是 draft 子树复用的启发式，不代表不同前缀的状态等价。LLaMA2-70B 等与 sequential/tree 草拟比较，Table 3 复核时间主要移自 draft 阶段；App.A 限输入/输出各 512 token。确定性验收以目标模型为准，随机验收另有速度及 ROUGE 评价，不推出任意采样分布等价或高并发 P95。

### [Do LLMs Know When to NOT Answer?](https://arxiv.org/html/2407.16221v1)

v1 §§2–4/Table 1 在 CQA/MMLU/PopQA 多选分原本不可答、模型会错和正确作答；加 abstain 选项，比较严格提示、口头置信阈值和 CoT。拒答成功与原答题率须同时观察，不能从受限选项推出开放域校准或事实验证。

### [Chameleon: Images Are What You Need For Multimodal Learning Robust To Missing Modalities](https://arxiv.org/html/2407.16243v1)

v1 §§3.2–3.3/§§4.4–4.7、Tables 1–4 将文本渲染为像素，绕开相互依赖的输入分支。在 Food-101、Hateful Memes、MM-IMDb 等分类任务分开测试训练/测试缺失，与视觉、融合模型比较。排版、字体和分辨率是新依赖；不推生成式统一 tokenizer。与 Meta 同名生成模型不是同族。

### [DreamDissector](https://arxiv.org/html/2407.16260v1)

v1 §§4–5/Table 1/App.§7.3 在已经共同生成的 NeRF 学类别场，分别优化对象并转为网格。负向提示与独立合成基线的 CLIP/视觉对照局限于给定物体，遮挡、几何精修和既有场质量决定效果；对象可编辑不意味着该方法能预测交互状态。

### [A deeper look at depth pruning of LLMs](https://arxiv.org/html/2407.16286v1)

v1 §§3–4、Figs.1–4/附录 Figs.6–10；LLaMA-2/Mistral 7B 用 cosine 等和近似 Shapley 选块，单裁一块也可损 GSM8K。Mistral 只裁部分 attention 在 MMLU 不降，不等于 FFN/整块的等参数约束；从测试标签计算选择的分支只是 oracle 诊断。固定偏置或低秩 adapter 是恢复路径，减 KV 的架构推断未测线上时延。

### [PrimeGuard](https://arxiv.org/html/2407.16318v1)

v1 §§2–3、Fig.2、Tables 2–4 比较多路检查、固定系统提示和既有安全模型，分开看误拒、路由和规范组织的消融。各阶段仍由 LLM 预测，分类错会传播，额外判定与复核有成本；不提供任何权限证明、攻击工件或线上安全保证。

### [Imperfect Vision Encoders](https://arxiv.org/html/2407.16526v1)

v1 §2 Tables 1–2、§5 Tables 3–4/App.Table 10 用 MiniGPTv2 的 EVA-CLIP 和语言侧 LoRA 分别做干预。TSI/GTS 的视觉偏移和已见任务保持显示先查感知瓶颈有价值；单 A100 的训练 FLOP/耗时对照与视觉任务效果不是同一个口径。并非所有 VLM 都该只调视觉。

### [Patched RTC](https://arxiv.org/pdf/2407.16557v1)

v1 PDF pp.3–7：把 round trip 用于补丁作为输入或输出的重复生成评价，测的是模型能否给出彼此一致的答案，不是补丁是否正确。与 Arena-Hard-Auto 的五模型对照中，GPT-4-0125-preview 在 RTC 高于 GPT-4o，judge 分数却逆序；相似阈值也随任务改变，仓库任务链只执行一次。逆向和重生成增添调用成本；不把一致性分数当作验收，不据此采用自动修复或发布。

### [TLCR](https://arxiv.org/html/2407.16574v1)

v1 §§3–4 Figs.2–3、§6 从外部模型的修订对齐取 token 正负标记，训练判别器，将连续得分纳入 PPO。MT-Bench GPT-4 judge 与作者偏好任务的对照支持具体设置；修订器及对齐误差会污染局部标签，不等于从轨迹识别逐 token 因果贡献，也无跨 tokenizer 保持保证。

### [Shared Imagination](https://arxiv.org/html/2407.16604v1)

v1 §2/Fig.2、§3 分直接出题、故事上下文、视觉化分布和选项线索。不同模型可以猜中出题模型设定的虚构答案，说明一致性可来自共享语义与形式而非事实。拒答和样本条件影响分母，不能由该协议估计真实问题错误的相关性。

### [Data Mixture Inference](https://arxiv.org/html/2407.16607v1)

v1 §§3–6/Fig.3/Table 1 用 BPE merge 序和候选类别抽样的统计约束估计训练混合。已知混合重训 100 次，比对样本量/merge 量的敏感性，给出方法的局部可识别性。未知类别、复用旧 tokenizer 或采样漂移会改变估计；不把商业 tokenizer 推断当模型预训练实测配比。

### [Course-Correction](https://arxiv.org/html/2407.16637v1)

v1 §§2–5 Tables 1/3/4、§7.1 区分接续一段不良前缀后及时纠正和首轮避免暴露。两个 7B 模型做合成偏好 DPO，对照原模型与一般能力；judge、样本和前缀选择限制结论。已经流出的文本或执行副作用不能靠后文撤销（系统推断），不采用攻击过程或广泛抗绕过说法。

### [Task Haystack](https://arxiv.org/html/2407.16695v1)

v1 §§3–5 Tables 2–3/Fig.5 将 16 任务的混合 few-shot 上下文与单任务 ICL 比较，pass 是协议规定的五次抽样比较。两个 32K 开源模型的 replay、无关文本、重复相关示例及改写对照显示近因只能解释部分差距，拉长相关上下文也可变差。检索、应用示例与对改写的稳健须分测。

### [Recurrent Action Transformer with Memory v4](https://arxiv.org/html/2306.09459v4)

v3 已有 recurrent memory；v4 §§3–5、Figs.3–6/App.E 加入 Memory Retention Valve，对旧记忆与当前段写入作学习控制。Minigrid.Memory 拆 cache/记忆/MRV，长走廊 T-Maze 去 MRV 明显损保持。这是实际算法与反例变化，不仅加任务；ViZDoom 与迷宫证据仍不能推实际机器人长期记忆。

### [ConvNet vs Transformer, Supervised vs CLIP v3](https://arxiv.org/html/2311.09215v3)

v2 对照主要是 Base；v3 App.A Table 9 大规模 CLIP 族中 ConvNeXt 对 ViT 的形状偏好排序可反转。Tables 4–8 还分合成、变换和校准切片；模型/训练配方不是完全正交。只保存该反例，不把 Base 结果写成架构定律。

### [MAD-Bench v2](https://arxiv.org/html/2402.13220v2)

v1 已有文本与图像不匹配协议；v2 §3–5 Tables 1–3 从 850 扩至 1,000 对，并补不同视觉模型的防御对照。跨版分母不同；视觉识别正确不等于冲突时优先采信观测，提示校正只在给定 evaluator 与模型有效。不引用攻击提示或生成过程。

### [GenCeption v3](https://arxiv.org/html/2402.14973v3)

v2 已用图像—描述—图像的一致性。v3 §3 Tables 3–4 新增 DALL·E 3 与 Imagen2 对照（大体同序，视觉切片有并列）与每类 5 图的人类基线，文本重切片人类优势更明显。控制了部分生成器影响，不把循环自洽度作真值。

### [Dynamic Memory Compression v2](https://arxiv.org/html/2403.09636v2)

v1 已有按头学习 append/merge 与上训；v2 §5/Table 1 增 6×/8× 档，Fig.5 对照容量、吞吐及延迟拐点。Megatron-LM bf16，Llama2 7B/13B 单 A100 80GB SXM/H100 SXM、70B 双卡 TP；吞吐取 4K 路径最后 1K，最大可容纳 batch 随压缩改变。高档也会损能力，不能用扩大 batch 的吞吐代替固定负载、线上尾部或无损证明。

### [How Easily do Irrelevant Inputs Skew the Responses of Large Language Models? v2](https://arxiv.org/html/2404.03302v2)

v2 §3–4 Table 2 和 App.B.1 Table B.5 在错报率之外新增不确定比例及 100 个 EntityQuestions 样本分析；在所测的高相关干扰下，错报常更多但不确定表达反而减少。不宜把“模型没说不确定”当风险门槛；选择题和生成文本构造限制外推。

### [Does In-Context Learning Really Learn? v2](https://arxiv.org/pdf/2404.07546v2)

[v1 §6.2](https://arxiv.org/pdf/2404.07546v1#page=8) 已有同正确标签的随机与检索试验及标签多样性警告。v2 §6.2/Fig.6、App.G.4 Tables 11–13 的非正确标签样本检索/随机对照显示：错误类别中越相似的样本反可让模型更易沿错误标签，检索不总优于随机选择。这不是新的总体 ICL 理论；筛出正确/错误标签使用真实标签，是诊断而非部署可用路由。

### [Large Language Models Lack Understanding of Character Composition of Words v3](https://arxiv.org/html/2405.11357v3)

v3 App.A Tables 6–8 在 v2 英文字符/词元之外加入汉字、韩文音节内字母及日文。韩文的插删操作不能机械沿用同一字母单位，中文结果也不按预期训练语言频率排序；增量是题目和计数单位不可直接平移。不同文字和提示没有等难度对照，不据此评通用 tokenizer。

除明确披露的条件外，生产并发、到达率、尾延迟、SLO 与未报告的运行配置均为 Not Disclosed。本报告未复现原作者实验。

## 5. 缺口与下一步

无本窗可继续执行事项。以下为本窗终态保留项；不用于正面证据、Books 或无遗漏判断：

- [X-CLR](https://ai.meta.com/research/publications/x-sample-contrastive-loss-improving-contrastive-learning-with-sample-similarity-graphs/) 的 07-24 目录及摘要不证明所链正文已公开，arXiv v1 晚于本窗提交。需精确 workshop 稿的 OpenReview 公开历史、作者当日带日期正文，或可复查的当日公开快照。暂不入候选、Books 或覆盖背书；只重开该家族和实际归属日。
- [Z.ai Research](https://www.zhipuai.cn/zh/research)、[Seed](https://seed.bytedance.com/en/public_papers)、[ERNIE](https://ernie.baidu.com/blog/zh/)、[MiniMax](https://www.minimax.io/blog) 分别缺当日历史目录、完整 Seed 分页、ERNIE 技术旧档和 MiniMax 技术旧档（§2）。可接受覆盖该窗口的可读历史目录或具名带日期的原始技术正文；服务日志、空响应和当前搜索不能替代。只重开受影响来源/切片，不计零命中或齐全。
- 腾讯混元（含不可分割关联）、暂停的 OpenReview 项及 AI for Science 保持暂停；只有明确更改授权才重开，不作本窗正面证据。

窗外线索（不阻塞本窗）：OpenAI SearchGPT、DeepSeek API New API Features 的官方公开日为 07-25；由覆盖该窗口的日报处理，未在此冒充有效审阅。

## 6. 复核

复核者：`/root`（独立于本日报作者）
结论：通过

独立 PRE 校准覆盖本日分批拟入选及代表性排除；POST 核查本窗原榜归属、来源主题和停止范围、全部 36 个候选的唯一身份及精确证据适用范围，包括全部 8 个重要修订的实际增量。按来源/主题和理由抽检无设计增量的代表项（通用 CXL、应用性组合、同族 API 换版）及有纠错、风险和版本提示的排除，未重做 663 条宽列表逐项验收。X-CLR 日期及机构旧档缺口保留隔离。Ch31 独立写后核对实际段落与作者报告 pp.6–8，确认固定评分器与组合权重不同、留出排序和策略回归分开、旧方案保持；未认证部署，未复现作者实验或全站扫描。V3 校验、本地链接和 `git diff --check` 通过。
