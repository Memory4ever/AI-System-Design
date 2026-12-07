# Daily Research — 2024-04-16

**规范：** V3
**窗口：** 2024-04-15 ～ 2024-04-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:56:48+08:00

## 1. 结论

最值得留下的是两个接口层面的变化。分词不仅会改变计算长度；在特定有限 Markov 源上，它能把足够多的字符依赖收进 token，使不追踪 token 历史的模型仍接近每原字符的最优交叉熵。偏好数据也不只用来拟合 reward：在可重建的文本环境中，它可以选择在线 rollout 的起点，而后缀仍由当前策略生成。这两个受限分支分别写入 Ch11 和 Ch32；没有把理论条件外推成自然文本或部署保证。

arXiv 历史 CS 公告原板有 276 条新公告、34 条跨列、224 条替换；这是宽板档位，不是候选规模。独立复核后保留 31 个材料家族（23 个首次公开论文、1 个模型/权重发布、7 个重要修订）。Idefics2 的发布对照提示可把图像采样与语言主干消耗的 token 预算分开；可选分图未在每个评价人口中受益。数字和模型能力均为所引作者版本的评价；未执行代码、复现、线上压测或主动安全测试。§5 单列未获公开日期证据的线索，不计入候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 Research RSS 切到 04-14～04-18；另核 [API changelog](https://developers.openai.com/api/docs/changelog#april-2024) 04-09～04-17。Batch API 的 [staff 公告原日期](https://community.openai.com/t/batch-api-is-now-available/718416.json) 换算为北京时间 04-16，见 §5。 | 已检查 | 无 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research) 与 [官方 News](https://www.anthropic.com/news) 对齐 2024 年 3～4 月 Claude 3、测评与安全技术切片，定点查询 04-15。 | 已检查 | 日期/主题切片未见本窗合格增量。 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 8 页](https://deepmind.google/blog/?page=8) 至[第 9 页](https://deepmind.google/blog/?page=9) 的目标期切口；[Google Research Blog](https://research.google/blog/) 2024 年 4 月切片读到 04-12～04-17，另按 foundation/VLM/eval 定点查 04-15。 | 已检查 | 04-12 音频分离、04-16 minimum cut、04-17 AR 语音均非本窗；Scaling (Down) CLIP 的同核心首公开待定，见 arXiv 与 §5。 |
| SRC-META-AI | [官方 Blog 第 8 页](https://ai.meta.com/blog/?page=8) 跨 04-11 OpenEQA、04-15 MathGPT、04-18 Llama 3；另核 [V-JEPA](https://ai.meta.com/research/publications/revisiting-feature-prediction-for-learning-visual-representations-from-video/) 02-15 作者报告。 | 已检查 | MathGPT 是应用案例，披露不足以核验新训练/推理机制；V-JEPA 为旧正文重发。 |
| SRC-QWEN | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 跨 04-02 Qwen1.5-32B、04-16 CodeQwen1.5；本窗未见相关首发。 | 已检查 | 只覆盖可见公告切片。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/) 早期模型切片加 [官方仓库](https://github.com/deepseek-ai) 的 DeepSeekMath、DeepSeek-V2 定点；5 月 V2 不挪入本窗。 | 已检查 | 现有更新页不是 2024-04 的逐日快照。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)、[MoonshotAI](https://github.com/MoonshotAI) 的 2024-04 Kimi、长上下文/训练技术定点检查。 | 已检查 | 现行目录没有完整 2024 年 4 月日存档；所核公开入口未发现本窗原文。 |
| SRC-TENCENT-HUNYUAN | 用户暂停本批来源，本窗授权不适用，未发请求。 | 不适用 | 不作覆盖断言。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[官方发布说明](https://docs.z.ai/release-notes/new-released) 与 [zai-org](https://github.com/zai-org) 的 2024-04 GLM 主题日期切片。 | 已检查 | 当前发布说明不能替代历史日存档；未发现本窗新正文。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 及 2024 年官方 API。论文 token 0/20/40、博客 0/20，读至 `has_more=false`；实返论文 47/52、博客 2/31。目录 04-15 的 HQ-Edit 指向次日 arXiv，目录本身不证明独立首发。 | 受阻 | 声明数与实返差额未知；HQ-Edit 的 04-13 建仓亦不能确认早期公开权限，见 §5。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/) 切片与 [ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE) 搜索 2024 年 4 月架构/训练/推理。 | 已检查 | 当前博客和仓库非 2024 年连续归档；未发现合格原文。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/) 与 [官方仓](https://github.com/XiaomiMiMo) 最早的 MiMo 模型发布线在 2025；2024-04 尚无该项目来源。 | 不适用 | 无 |
| SRC-MINIMAX | [英语技术博客](https://www.minimax.io/blog)、[中文发布页](https://www.minimax.cn/news/通用大模型abab65系列)、[官方仓库](https://github.com/MiniMax-AI) 与 [Agent Blog](https://agent.minimax.io/docs/techblog) 定点查 2024-04 文本/MoE；abab 6.5 是 04-17。 | 已检查 | 当前目录非逐日归档；未发现 04-15 原文。 |
| SRC-ARXIV | [Mon, 15 Apr 2024 官方公告存档](https://web.archive.org/web/20240415045515id_/https://arxiv.org/list/cs/new)，三组到页尾，按 ROADMAP 主线定点题摘及版本核验；跨列三项另核 DOI 登记。原件定位、筛选及修订见 [DISCOVERY](../_sources/daily-20240416/DISCOVERY.md)。 | 已检查 | Scaling (Down) CLIP 的 TMLR 早稿可见日期待定；其余见 §5。 |
| SRC-OPENREVIEW | 按需：仅定点核 [ICLR 2024 训练 V-cycle](https://openreview.net/forum?id=BI1N3lTWtn) 与 [TMLR Scaling (Down) CLIP](https://openreview.net/pdf?id=t4nnCi5AO6) 同核心早稿，不扫会议列表。 | 受阻 | 论坛及 notes API 返回访问挑战；ICLR 同稿另有会议公开规则旁证；仅 TMLR 的首公开未决，按 §5 隔离。 |
| 表外：[Hugging Face M4](https://huggingface.co/blog/idefics2) | 定点核 Idefics2 的作者发布、配套模型卡及前一源日 config 线索的身份；无 Hugging Face Papers 常规扫描。 | 已检查 | 发布当日公开文本与权重入口可见；内部训练机制与线上延迟不由发布页保证。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sample-Efficient Human Evaluation via MAD](https://arxiv.org/html/2404.08008v1) | 2024-04-15 | 用回答分歧和多样性选择昂贵人工比较的样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Analyzing LLM Performance on Code Summarization](https://arxiv.org/html/2404.08018v1) | 2024-04-15 | 比较标识符和结构删改，暴露摘要评估的词面泄漏式混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Latent Guard](https://arxiv.org/html/2404.08031v1) | 2024-04-15 | 词表匹配改为在冻结 encoder 上学习有条件的概念检测；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Variance-reduced Zeroth-Order Methods](https://arxiv.org/html/2404.08080v1) | 2024-04-15 | 用周期基准控制零阶估计的 batch 噪声，换取 refresh 成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Distilling Reasoning via Explaining Solution Programs](https://arxiv.org/html/2404.08148v1) | 2024-04-15 | 从已知正确程序倒推解释再训练 reasoner，分离提示与实现采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Language Model Prompt Selection via Simulation Optimization](https://arxiv.org/html/2404.08164v1) | 2024-04-15 | 分离候选构造与有预算的代理试验，以不确定性分配真实评测；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Measuring Cross-lingual Transfer in Bytes](https://arxiv.org/html/2404.08191v1) | 2024-04-15 | 同 byte 字表下以匹配困惑度的等效目标语言数据比较迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Salience-Based Adaptive Masking](https://arxiv.org/html/2404.08327v1) | 2024-04-15 | 估计 patch 显著性后允许 mask 难度按样本调整；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Emerging Property of Masked Token](https://arxiv.org/html/2404.08330v1) | 2024-04-15 | 分别约束 mask 初始与逐层读出的异质性，改变视觉预训练收敛曲线；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Toward a Theory of Tokenization in LLMs](https://arxiv.org/html/2404.08335v1) | 2024-04-15 | 特定源与编码下，可把跨字符依赖转入 token，改变预测难度；2 + 2 + 3 = 7 | 深入完成 | 整合 · MODEL-TOKENIZER [Ch11](../../../../books/part-02-model/11-tokenizer.md#当-token-进入-scaling-contract比较单位必须回到信息量) |
| [Learning to Rebalance Multi-Modal Optimization](https://arxiv.org/html/2404.08347v1) | 2024-04-15 | 把整模态统一衰减改成坐标抽样与无偏校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Look at the Text](https://arxiv.org/html/2404.08382v1) | 2024-04-15 | 多选题的首 token 与生成答项分歧会改变扰动鲁棒性的判断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多选接口先固定候选机会再解释能力与安全) |
| [AdapterSwap](https://arxiv.org/html/2404.08417v1) | 2024-04-15 | 数据分片定位到 adapter，相关性选路不能接管 ACL 或实际撤回；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限撤回路径不附带安全保证 |
| [Dataset Reset Policy Optimization for RLHF](https://arxiv.org/html/2404.08495v1) | 2024-04-15 | 用离线前缀重置起点，再由当前策略收集新 suffix，而非只拟合 reward；2 + 2 + 3 = 7 | 深入完成 | 整合 · TRAIN-PPO [Ch32](../../../../books/part-04-training-system/32-ppo.md#从整条-outcome-到可重放的局部-credit) |
| [Efficient Interactive LLM Serving with Proxy Model-based Sequence Length Prediction](https://arxiv.org/html/2404.08509v1) | 2024-04-15 | 入队用长度代理变更顺序，不必改 iteration batching 或 KV；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 · INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Online Safety Analysis for LLMs](https://arxiv.org/html/2404.08517v1) | 2024-04-15 | 量化流式早告警的残余危险、误拒与端到端开销；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 · PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Generalized Contrastive Learning for Multi-Modal Retrieval and Ranking](https://arxiv.org/html/2404.08535v1) | 2024-04-15 | 让对比损失读取等级标注，而不是将非正例统一为负；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CATP](https://arxiv.org/html/2404.08567v1) | 2024-04-15 | 用 Q-Former 的图像跨注意力决定给下游 LLM 的 query 数；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lossy Image Compression with Foundation Diffusion Models](https://arxiv.org/html/2404.08580v1) | 2024-04-15 | 将量化误差视为去噪起点，分离发送信息与 decoder 合成细节；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Sliding Down the Stairs](https://arxiv.org/html/2404.08602v1) | 2024-04-15 | 受控源的 latent 相关性可让低阶初始化方向帮助学习高阶特征；2 + 1 + 3 = 6 | 标准完成 | 仅报告 |
| [Regularized Gradient Clipping](https://arxiv.org/html/2404.08624v1) | 2024-04-15 | 在局部 PL* 条件下定出带正则的裁剪何时可收敛；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Pre-training Small Base LMs with Fewer Tokens](https://arxiv.org/html/2404.08634v1) | 2024-04-15 | 把大 checkpoint 的前块作为同族小模型初始化，拆开新增 token 与既有训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Probing the 3D Awareness of Visual Foundation Models](https://arxiv.org/html/2404.08636v1) | 2024-04-15 | 拆出单视图几何可读性与跨视图点对应，不沿用语义指标替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Introducing Idefics2](https://huggingface.co/blog/idefics2) | 2024-04-15 | 原图纵横比及灵活分辨率不要求 LLM 等比例读取 visual token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原作者可比配置用于展示预算取舍 |
| [Vision Transformers Need Registers — v2](https://arxiv.org/html/2309.16588v2) | 2024-04-15 | 重要修订：检查 registers 代替异常 patch 的诊断、仍保局部信息的证据；不重复评分 | 深入完成 | 仅报告 |
| [Safe-VLN — v2](https://arxiv.org/html/2311.02817v2) | 2024-04-15 | 重要修订：补导航安全约束对传感器布局的反例；不重复评分 | 深入完成 | 仅报告 |
| [Safe-CLIP — v2](https://arxiv.org/html/2311.16254v2) | 2024-04-15 | 重要修订：增加把安全视觉 encoder 接到 LLaVA 的生成评测；不重复评分 | 深入完成 | 仅报告 |
| [Lyrics — v2](https://arxiv.org/html/2312.05278v2) | 2024-04-15 | 重要修订：新增少样本提示及视觉语言对齐训练的对照；不重复评分 | 深入完成 | 仅报告 |
| [Increasing Trust in Language Models through the Reuse of Verified Circuits — v3](https://arxiv.org/html/2402.02619v3) | 2024-04-15 | 重要修订：给出经纯加法初始化后再学习混合加减法的局部诊断；不重复评分 | 深入完成 | 仅报告 |
| [Re-Ex: Revising after Explanation — v2](https://arxiv.org/pdf/2402.17097v2) | 2024-04-15 | 重要修订：把模型内部证据和外部证据分开验收事实修订；不重复评分 | 深入完成 | 仅报告 |
| [Provably Robust DPO — v2](https://arxiv.org/html/2403.00409v2) | 2024-04-15 | 重要修订：噪声比较增加 IPO/SLiC，新增更大 policy 的不同 judge 对照；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Sample-Efficient Human Evaluation via MAD](https://arxiv.org/html/2404.08008v1)

v1 §3、§4.1–4.6、§6：为不同模型对选择输出分歧大且彼此多样的指令，人工三选一（左/右/平），再用 Elo 聚合。八个模型、知识/数学/写作/编程各场景每对 10 条，单场景 280 对；随机与不同选择策略用于对照。该协议适合找区分模型的样本，不是从实际流量均匀估计胜率；生成候选、相似度代理和人工复核都需预算。仅保为有限的人评采样案例。

### [Analyzing LLM Performance on Code Summarization](https://arxiv.org/html/2404.08018v1)

v1 §3–4、表 1–2：CodeXGLUE 上分别删除注释、函数名和结构标记；函数名删除常较伤 BLEU-4，参考 docstring 与函数名的词面相似使分数难和代码语义理解等同。不同变换对可读性和信息破坏并不等量；BLEU/BERTScore 的相关性也不是所有评价器都无增益。改变的是这类数据的验收对照，需要名称盲测和保持语义的改名；不据此将结果写成代码理解通用结论。

### [Latent Guard](https://arxiv.org/html/2404.08031v1)

v1 §3.2–3.4、§4.1–4.3、附录 C：在冻结文生图文本 encoder 上学习比较提示与受限概念的空间，部署时概念库可变，给生成前过滤提供额外信号。受测试集、比较算法以及阈值影响，概念相似度存在误拒和漏放；对照只支持所测数据中的检测改进，不授未见语域或输出图像的安全保证。仅保防御结论，不复述测试绕过素材；已有审核不能被输入分数替代。

### [Variance-reduced Zeroth-Order Methods](https://arxiv.org/html/2404.08080v1)

v1 §3.2–3.3、§4.1–4.3、表 1–2 与附录 E：两次 forward 差分避免保留反向图，但小批噪声大；周期刷新参考点的全批估计，同一小批在新旧点的差作为控制变量，在位扰动和 seed 重放减少额外存储。DistilBERT/RoBERTa-large FP32 及 GPT-2/OPT（6.7B BF16）所测任务多优于 MeZO，表中若干比较仍明显落后一阶 SGD。内存、额外 forward、刷新及学习率要联合验收，不能由降低方差推出普遍净加速；仅报告。

### [Distilling Reasoning via Explaining Solution Programs](https://arxiv.org/html/2404.08148v1)

v1 §3.2–3.4、§4.1–4.4、表 2–4：训练时 explainer 看到已知解并写理由，学生只由题预测提示，固定 coder 消费提示；竞争编程按可执行样例评分。固定实现样本总数时，让 reasoner 产出不同解法优于围绕单一提示多次实现；完整解释并不在每个 solve@k 胜出。结论只到 CodeContests/补充竞赛集、教学解可得和额外采样预算，不授自然语言推理普遍提升或无污染；仅报告。

### [Language Model Prompt Selection via Simulation Optimization](https://arxiv.org/html/2404.08164v1)

v1 §§3–5、§6.1–6.3、图 4–7：先对候选 prompt 做低维表征，再以不确定性决定调用哪些真实模型反馈，降低昂贵逐个试探；一致性只加在论文设定的代理选择阶段，不覆盖 autoencoder 所限定的搜索空间。GPT-3.5-turbo/text-davinci-003 的排序、首字母等小任务和潜空间直接搜索对照是有限样例；候选预处理、调用费用、打分绑定任务及模型版本，故仅报告。

### [Measuring Cross-lingual Transfer in Bytes](https://arxiv.org/html/2404.08191v1)

v1 §3.1–3.5、§4–5、表 2 / 图 3–4、§7：byte 字表固定后，以目标语言从头训练曲线作参照，把相同 PPL 所需训练量差解释成该配置的等效转移数据。mC4 十个目标语言上相近结果不等同语言无关因果：仍有明显较佳/较差初始化及不可排尽的语料交叉，且训练目标是 PPL，目标间测试集并非同人口。仅作为预算测量工具，不写成跨语言收益定律。

### [Salience-Based Adaptive Masking](https://arxiv.org/html/2404.08327v1)

v1 §§3–5、§6.2–6.5、图 3–6：把基于 patch 的显著性用于挑遮挡位置，固定率对照先验证不同 rate 的稳定区间，再让 mask 比例随样本。ImageNet-1K 的 MAE 等比较呈现更快的训练曲线及 fine-tune/线性探针收益；显著性与目标任务不必一致，额外计算与每样本可见 token 的分布也改变。仅支持特定视觉 MIM recipe，非通用掩码率或 wall-clock 保证。

### [Emerging Property of Masked Token](https://arxiv.org/html/2404.08330v1)

v1 §§3–4、§5.1–5.4：通过熵派生量描述 masked/visible 差异，约束起点较异质且逐层缩小差异。相同 8×RTX 3090 配置下，SimMIM/MAE/BootMAE/ConMIM 的 ImageNet 曲线用 RAUC 和目标精度 epoch 比较，消融区分两类约束；曲线面积和少用 epoch 不等端到端 wall-clock，目标或 dataset 变更也未验证。仅报告。

### [Toward a Theory of Tokenization in LLMs](https://arxiv.org/html/2404.08335v1)

v1 §§2–4 / §6、Assumption 4.2、Theorems 4.1/4.3/4.5：带正转移概率下界的遍历 Markov 源，合适 LZW 词典加 greedy 编码可使 token-unigram 达到每原字符的渐近损失界，误差随词典预算变动；论文特定 sequential-BPE/split 版本有单独条件和较弱界，不能代所有 BPE。受控高阶字符源试验中的优化失败及分词例证与形式结果分别陈述；不证明任意 Transformer 学不了 Markov，亦不证明 token 统计独立或开放语料同样获益。写入 Ch11 Scaling Contract 的压缩反例之后，对比「压缩可破坏可学性」与「合适切分可封装相关性」；计量按原字符而不是 token 数。

### [Learning to Rebalance Multi-Modal Optimization](https://arxiv.org/html/2404.08347v1)

v1 §III-B/C、§IV-A/C/E、表 II–III：先为各 modality 选择更新坐标数量，再依重要性抽样；AMSS+ 加权校正估计。音视频、图文和 NVGesture 比较与均匀抽样消融支持「整路衰减不是唯一解」；某些最强单模态仍可赢未经平衡的融合，估计误差、额外采样和 task-specific 头不能省略。局部融合网络不支持基础 VLM 的普遍训练策略，仅报告。

### [Look at the Text](https://arxiv.org/html/2404.08382v1)

v1 §§2–3、表 1、3、6：对同样的 MMLU 问题拆首 token 条件分数和自由生成后抽取的答项，以标签、文字、次序扰动的答项熵衡量稳定性。Gemma-7B 的读口分歧与稳健性差较大；低分歧的 Mistral-7B 两种读口接近，且抽取器要判拒答/无答案，不能把「生成」视为天然真值。Ch66「多选接口」已有首位 logits 与最终答案可能不是同一输出事件，以及固定评价读口的约束；本日为受限外部证据补充，不重复写书。

### [AdapterSwap](https://arxiv.org/html/2404.08417v1)

v1 §4.1–4.4、§5.1–5.5、表 3–4：冻结基座并按数据分片训练 LoRA，相关性检索只在允许的 adapter 中选择，撤回针对相关分片资产重训/卸载。4 个 7B 级基座的 C4 站域对照以访问集合和文档续写 PPL 变化验证「该适配器的暴露面变了」，不证明无提取、底座未见数据或其他 shard 无同份事实。训练和计时设置为单 80GB A100、10 epochs、batch 20，C4 rank 64；不是线上并发证据。生产若考虑该设计，还需独立校验策略绑定、数据副本、索引、缓存和已在途状态；未做测试。Ch71/72 已区分租户身份、adapter 资产与安全 authority；该局部实验不足以写成新通用安全机制或删除保证。

### [Dataset Reset Policy Optimization for RLHF](https://arxiv.org/html/2404.08495v1)

v1 §4 算法 1、§5.1 定理 5.7/附录 A、§6.1–6.4 表 1–3 及 HH 对照：用离线偏好轨迹中的 prompt 加已有回答前缀重置，当前策略走后缀；旧前缀不变成 on-policy action，亦不是为了比较单步反事实信用。理论限可重置环境、覆盖比较策略及 reward/Q 可估，证明使用 NPG；实验改用 PPO 式更新，在 Pythia-2.8B TL;DR 的三 seed GPT-4 judge 下胜率较普通 PPO 高，但 reset 比例对照为单 seed 且并不逐档单调，迁移集亦非所有基线均弱于 DR-PO。奖励、重载/预填和后缀生成分别计价；从真实初态部署要另验。写入 Ch32「从整条 Outcome 到可重放的局部 Credit」，与同 episode 的 counterfactual reset 并列。

### [Efficient Interactive LLM Serving with Proxy Model-based Sequence Length Prediction](https://arxiv.org/html/2404.08509v1)

v1 §3、§4.1–4.3、表 1、图 4–9 与 §6：BERT-base 代理按提示预测输出长度/桶，短任务优先、调度不负责重写 KV 布局；2×16GB V100、LMSYS 对话及生产到达轨迹，在无 batching、动态、连续三种同类 FCFS 对照下测试。更大 batch 时重新排序收益收窄；512-token 代理的截断、预测服务成本、误排序与长请求等待是反侧；论文的平均 JCT/吞吐不等用户尾 SLO，实际输入输出分布、精度和线上生产性能不作外推。Ch56 已区分 estimated work 与期限、aging、实际页/完成时间对账，现有论点承接，不增写。

### [Online Safety Analysis for LLMs](https://arxiv.org/html/2404.08517v1)

v1 §3.2、§4.4、§5.1–5.3、§8：流式方法以小前缀或可取得的模型读数提前报警，作者分别报告 safety gain、residual hazard、availability cost、分类性能和运行时间；在 TruthfulQA/RealToxicityPrompt/MBPP 等不同任务，各方法有不同强弱，没有全域最优。有限历史模型与分数阈值不能代表当下服务；检测到不等已阻止发送，流式误拒和追加开销须另测。Ch72 已区分 activation detector、输出授权、到达时刻和已发送 prefix，不重复写。只采用防御评价。

### [Generalized Contrastive Learning for Multi-Modal Retrieval and Ranking](https://arxiv.org/html/2404.08535v1)

v1 §§3.1–3.4、§4.1–4.3：多值相关度用于权重和排名目标，比较同域、未见 query、未见文档与 zero-shot；CLIP 二值对比是基线，排序效用按 NDCG 衡量。真实等级来源、划分和模型输入字段左右结果；表中相对涨幅不是 corpus-independent 收益，也不是 RAG 最终答复的质量度量。仅报告等级监督的受限实验。

### [CATP](https://arxiv.org/html/2404.08567v1)

v1 §2 算法 1、§3.1–3.3 表 1：BLIP-2 的 Q-Former 用 head/层投票对 query 作选择，缩小进入 2.7B decoder 的序列。受测 10% VQA 子集保留一半 query 时第一层方案 44.17%，全量 52.14%、self-attention 基线 44.22%；优势随保留率变化，极重剪时对小分母得来的倍数不是性能加速。没有同质量端到端延迟与各阶段开销，限 BLIP-2，不把 cross-attention 当通用视觉信息保真。仅报告。

### [Lossy Image Compression with Foundation Diffusion Models](https://arxiv.org/html/2404.08580v1)

v1 §§4–5：编码方发量化 latent，参数估计器给量化和逆扩散起点；冻结预训练 latent diffusion backbone，只走后段去噪，不等零训练或零 decoder 成本。Vimeo-90k 训练的控制侧，在 Kodak/CLIC/MS-COCO 用感知、失真及主观偏好分别比较；部分比较涉及不同码率或有私有训练集，CLIC 还因显存要求 crop。逼真不是源图真实细节，尾延迟/吞吐未有生产证据；只留低码率感知 codec 的案例。

### [Sliding Down the Stairs](https://arxiv.org/html/2404.08602v1)

v1 §§2.2–2.4、§3.1–3.2、表 1 与 §4：混合 spike 模型用独立和相关隐变量对照，在给定球面 perceptron、在线 SGD/步长及弱恢复定义下，启用低阶方向信息能使高阶 spike 更快对齐；无相关时对应梯度项消失，弱恢复更难。双层模拟只补方向性，不证明通用深网、自然文本或 curriculum 都有同一指数。仅报告具体受控现象。

### [Regularized Gradient Clipping](https://arxiv.org/html/2404.08624v1)

v1 §1 定理 1.1/1.2、§1.2、§2：在初始化邻域的 PL* 与给定网络宽度等条件下，正则裁剪控制更新并可推出所述收敛；不是任意非凸目标或普通 clipping 的保证。作者的实验限所测网络和图像任务，未覆盖大模型分布式训练、混合精度和真实训练吞吐，也不要求以该算法替换现行基线；仅报告。

### [Pre-training Small Base LMs with Fewer Tokens](https://arxiv.org/html/2404.08634v1)

v1 §§2–4、表 3、5–6 与 §7：保大模型 checkpoint 的前几块再继续训练小模型；低数据分支从 OpenLLaMA-3B 到约 1.5B，用 1B 独特 token 但可多轮；另做 GPT-2 同族、同语料的 matched steps 与随机初始化对照。A6000 的小模型追加实验不能从账里删除教师训练，减少独特 token 不等同减少总曝光、计算量或任意小架构均可复用。仅保同架构继承的局部 evidence。

### [Probing the 3D Awareness of Visual Foundation Models](https://arxiv.org/html/2404.08636v1)

v1 §§2–3.3、表 1、图 2–6、附录 C：冻结视觉骨干上，深度/法线用单视图 probes，而跨视图点对应从 dense features 直接测。DINOv2 的几何探针结果普遍好于若干有强语义能力的视觉模型，但训练数据、目标、模型尺度不一，不能归因于某一个 pretraining 信号。静态对应不等 world dynamics 或行动安全，留作视觉表示的有限验收反例。

### [Introducing Idefics2](https://huggingface.co/blog/idefics2)

04-15 的作者发布本文、`Improvements over Idefics1`、首表与同期链接的[官方模型卡](https://huggingface.co/HuggingFaceM4/idefics2-8b)：继承 NaViT 的原纵横比/灵活分辨率（发布页上限 980×980），vision encoder 后以 Perceiver pool 压成固定长度再经 MLP 投影，与文本拼接；不分图的每图 64，四块子图加整图时为 320。8B 的同发布两配置中，TextVQA 70.4→73.0、DocVQA 67.3→74.0，MMMU val 43.5→43.0；各指标分别用作者表所列 split。分图增加图像 encoder 及 LM 输入成本，精度、硬件、batch/并发、完整耗时未披露。跨模型结果同时更换骨干、OCR 训练数据和融合接口，不能将其归因于池化/纵横比；已有 Ch23 的 Perceiver 和视觉 token 预算说明，此处只留同期资源取舍实例。更早 config 的公开性未凭此次发布逆推。

### [Vision Transformers Need Registers — v2](https://arxiv.org/html/2309.16588v2)

对照 [v1](https://arxiv.org/html/2309.16588v1) 的寄存器/异常 patch 主机制，v2 追加 §3 的输出范数比较与附录 D.1–D.3、表 4–5：DINOv2 等正常 patch 的局部 probe 与寄存器的全局信息读出并存，并非「每个异常 token 都可无损删除」。空间注意图、拟合 probe 与某些固定视觉 backbone 的效用是不同证据；不把附录扩展写成新算法或通用 token 解释。仅报告新增诊断。

### [Safe-VLN — v2](https://arxiv.org/html/2311.02817v2)

对照 [v1](https://arxiv.org/html/2311.02817v1)，v2 §IV-B/C、表 IV–V 的传感器布局和消融显示：模拟 R2R-CE 上某些高度的 3D LiDAR 对比 2D 有益，但较低安装位或融合布局反而劣化；训练/验证是否用 occupancy mask 也应分别核。更宽观测不等安全；遮挡与模拟深度误差仅是作者的可能解释，没有真实机器人部署证据。仅报告这一安全反证。

### [Safe-CLIP — v2](https://arxiv.org/html/2311.16254v2)

对照 [v1](https://arxiv.org/html/2311.16254v1) 已有检索/图像生成，v2 §4.5 表 5 增加 LLaVA（Llama-2-13B-Chat）的图到文实验；更换 visual encoder 后三个人口在 GPT-3.5 标签及 Perspective API 的毒性读数下降，仍未归零。外部标签、图类别和输出质量一起变化；不以固定评估器宣布新 encoder 可替代输出审核，也不批准潜在绕过或安全承诺。仅报告拓展边界。

### [Lyrics — v2](https://arxiv.org/html/2312.05278v2)

对照 [v1](https://arxiv.org/html/2312.05278v1)，v2 §5.6 / 表 6 新加 VQAv2、RefCOCOg 与 LLaVA-Bench 的 0/少样本条件，随机示例取五种 seed；图 4 另区分 alignment 预训练量和更新部件。给一例在若干条件可增益，但示例与预训练改变不同变量，并未排尽 backbone、规模和数据质量的影响。追加证据用于明确 few-shot 的协议边界，不固化模型配方。

### [Increasing Trust in Language Models through the Reuse of Verified Circuits — v3](https://arxiv.org/html/2402.02619v3)

公告使用这一题名；对照 [v2](https://arxiv.org/html/2402.02619v2)，v3 附录 J 图 20 与新增 K 给出先从低损失纯加法 checkpoint 起步再学混合加减，在任务内跟踪按位损失与被复用的方向。初始化和算术语料强受控，不能由若干可解释节点宣告自由语言任务的共享电路可靠；只报告这项复用条件证据。后续统一题名不改本次事件身份。

### [Re-Ex: Revising after Explanation — v2](https://arxiv.org/pdf/2402.17097v2)

与 [v1](https://arxiv.org/pdf/2402.17097v1) 的比较表与步骤消融对照，v2 §3.2 表 3 新拆内部知识与外部检索：在 FactScore 的 GPT-3.5、GPT-4 设置中，最终全流程的内部证据配置劣于对应外部证据配置，但单步骤的内部/外部对照并不总同向。它限定了事实修订中证据来源的重要性，不能用外部来源名称担保事实真实，也不能把 GPT-3.5 的强差额移给其他任务。只报告修订的边界对照。

### [Provably Robust DPO — v2](https://arxiv.org/html/2403.00409v2)

与 [v1](https://arxiv.org/html/2403.00409v1) 对照，v2 §6 表 1 在 IMDb 噪声对照加入 IPO 与 SLiC；表 3 从单一 GPT-2-large 策略汇报改为按各自 SFT 报相对赢率，并加 Llama-2-7B policy/GPT-4 judge，与小 policy/Llama-2-13B-chat judge 非同测量人口。随机翻转噪声的假设及 §4 估计界并未由新表推广到偏好系统性偏差，不能跨列比较改善幅度或升格成生产鲁棒保证。仅报告修订证据。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **终态隔离候选考察（未计入候选）**：[Scaling (Down) CLIP arXiv v1](https://arxiv.org/html/2404.08197v1) 在本窗公告，[TMLR 同核心论文](https://openreview.net/pdf?id=t4nnCi5AO6) 标 04/2024，[投稿附件](https://openreview.net/notes/edits/attachment?id=C7ObH9WSNG&name=pdf) 有同核心正文但无可证的公开日期。论坛、revisions 与 notes API 未返回可用日期。定点重开用原论坛的带日期公开修订记录、目标日以前的同核心作者稿，或同等约束的出版社记录；不将本窗算作者首发。
- **终态隔离归属线索（非本窗正面证据）**：[HQ-Edit](https://arxiv.org/abs/2404.09990) 的 04-15 为 Seed 目录字段；[HF 作者数据仓](https://huggingface.co/api/datasets/UCSC-VLAA/HQ-Edit) 与 [历史卡](https://huggingface.co/datasets/UCSC-VLAA/HQ-Edit/blob/5cc857e735244781691683b2986d136e31eb6bb5/README.md) 显示 04-13 建仓/提交，不证明当时已公开；[04-16 CS 原板](https://web.archive.org/web/20240416042920id_/https://arxiv.org/list/cs/new) 和 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2404.09990) 已确证 arXiv 04-16。定点重开仅等待带日期的作者公开卡/站点原件或当时公开仓快照，分清数据 artifact 与论文正文；不据目录日期改归属。

- **覆盖边界**：Seed 的分页声明差额，以及 DeepSeek、Moonshot、Z.ai、ERNIE 与 MiniMax 日档不完整，只在获得对应 04-15 官方快照、具名正文或可复查缺页时恢复；暂停入口只在范围授权变化时恢复。

窗外交接，不阻塞本窗：OpenAI Batch API 的官方 staff 公告原字段 `2024-04-15T17:19:47.059Z` 为北京时间 04-16，按该源日交接；04-16 CodeQwen1.5 与 04-17 MiniMax abab 6.5 按各自日期，不在本日报展开。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

对照原榜 N/C/R 三组、旧正文与定点来源，检查入选的精确版本、准入及各自证据边界。Idefics2 的作者发布补入当日，早期配置公开性不由它逆推；修订只采用变化的诊断或评价。抽检了旧 ICLR V-cycle、纯应用 RAG/区块链 Agent、RULER/PruMerge 与安全材料；把仅限 ICLR 摘要标签分类的文本表示对照移回发现记录。核对 Seed 实返分页和 TMLR 附件能证明的范围，保留精确重开条件。不以机器校验替代本次复核。

Books 写后独立检查：主会话写入；日报作者 `/root/apr16_v3` 未写 Books，已核对 Ch11、Ch32 实际新增段、紧邻旧论点与原文条件，两段通过。
