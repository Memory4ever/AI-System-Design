# Daily Research — 2024-08-24

**规范：** V3
**窗口：** 2024-08-23 ～ 2024-08-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:27:25+08:00

## 1. 结论

本窗值得写入书稿的是三个原先容易混淆的边界：PEARL 提前算首位、暂续下一段，但验证权和提交权不变；Show-o 用同一主干分别承载因果文本与图内双向迭代，不把共享模型等同同一生成顺序；PAB 缓存的是某次刷新产生的 Attention 输出，按空间、时间和 cross-attention 各自校验近似预算。前者入 Ch48，后二者入 Ch24，均保留正确性、质量、资源或回退条件。

按唯一家族收录 36 项：33 个本窗 arXiv 新稿事件（含定点归并的同家族工件和技术稿）、3 个实质修订。30 个标准审阅、6 个深入审阅；三处写后复核通过。不把原榜的 363/54/222 个位置当作研究队列或候选数量。

## 2. 来源覆盖

[发现记录](../_sources/daily-20240824/DISCOVERY.md)存放目标日原榜、日期、去重和筛选依据。未查每周来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)用 08-20 微调发布与 08-26 webinar/教育公告夹住目标日，按训练、推理及研究限窗。 | 已检查 | 可见 RSS 未出现 08-23 的主题新稿。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 版本](https://platform.claude.com/docs/en/release-notes/overview)，核 08-23 Claude/模型训练、解释性和 Agent，旁对同月 API 邻界。 | 受阻 | 当前可见研究 archive 未达该日。 |
| SRC-GOOGLE-AI | [Research 八月目录](https://research.google/blog/2024/08/)出版端可见 08-09、16、21 两项及 22；[DeepMind Blog 旧页](https://deepmind.google/blog/page/9/)与[原论文目录](https://research.google/pubs/)限日期和主题。 | 受阻 | 现月级 Blog 与作者域未恢复 08-23 论文完整切片。 |
| SRC-META-AI | [FAIR 第13页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)08-20/08-23 至 09-05；Tango 2 与 [早期 arXiv](https://arxiv.org/abs/2404.09956)同族；定点核 [Sapiens 项目](https://www.meta.com/emerging-tech/codec-avatars/sapiens/)与日榜 v1。 | 已检查 | Tango 2 编目不将已公开方法挪日；Sapiens 的人体视觉任务不改变本项目通用机制。 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml)08-09 Qwen2-Audio 至 08-29 Qwen2-VL，日期带 +08:00。 | 已检查 | 可见条目无 08-23 新模型/训练稿。 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/updates/) 08-02 cache 至 09-05 V2.5，配合 [官方仓](https://github.com/deepseek-ai)限训练/推理。 | 已检查 | 日志未命中 08-23，不代其他论文。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)核 07-31 与 08-28，辅 [作者项目](https://github.com/MoonshotAI)按 08-23、长上下文/Agent 检索。 | 已检查 | 历史作者项目的可见有限入口，无具名当窗事件。 |
| SRC-TENCENT-HUNYUAN | 官方入口及不可分割材料按用户暂停。 | 受阻 | 仅在授权恢复后重查。 |
| SRC-ZAI | 首查 [Research](https://www.zhipuai.cn/zh/research) 可见截面止于 2025-12-09，[版本说明](https://docs.z.ai/release-notes/new-released)止于 2025-09-30，补 [GLM‑4](https://github.com/zai-org/GLM-4)与 [CogVideo](https://github.com/zai-org/CogVideo) 08-06/27 原记录。 | 受阻 | 当日研究页没有完整重放。 |
| SRC-BYTEDANCE-SEED | [2024 论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)英语 0/20/40、中文相应；[研究 Blog](https://seed.bytedance.com/en/research)及 Show-o 原作者项目定点。 | 受阻 | 2024 原年目录英文显示 47/52，中文历史资料未全显；Show-o 以 arXiv 和作者仓单独入选，不填补整个机构差额。 |
| SRC-BAIDU-ERNIE | [Research](https://ernie.baidu.com/zh/research/)当页止于 2025-06-30；[技术博客](https://ernie.baidu.com/blog/zh/)与[千帆版本](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)限目标日相关条目。 | 受阻 | 未恢复 08-23 原研究切片。 |
| SRC-XIAOMI-MIMO | [MiMo 原仓](https://github.com/XiaomiMiMo/MiMo)晚至 2025。 | 不适用 | 历史日尚无该来源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)可见尾界 2025-10-27，[中文](https://www.minimaxi.com/blog)跳转，补[具名仓库](https://github.com/MiniMax-AI)的图文/音视频、训练和长窗。 | 受阻 | 未恢复 08-23 中文或英文日档。 |
| SRC-ARXIV | [官方 Friday 08-23 CS 三段回放](https://web.archive.org/web/20240825063032id_/https://arxiv.org/list/cs/new) 363/54/222，按 12 类的主题查标题/题摘及有信号的精确替换版本。 | 已检查 | 周末快照是周五正文；全榜仅为定位入口。 |
| 表外：[AI21](https://www.ai21.com/blog/announcing-jamba-model-family/) | 具名查 Jamba‑1.5 的发布原文、带时区的[官方新闻稿](https://www.prnewswire.com/news-releases/ai21-introduces-the-jamba-model-family-the-most-powerful-and-efficient-long-context-models-for-the-enterprise-302228192.html)及本窗精确技术 v1。 | 已检查 | 权重发布 08-22 21:00 BJT；技术稿的本窗 arXiv 证据单列，不因后续博客链接倒推白皮书此前已公开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Editable Fairness: Fine-Grained Bias Mitigation in Language Models](https://arxiv.org/html/2408.11843v1) | 2024-08-23 | 把局部偏见修订与未编辑事实保持分开审计；2+1+2=5 | 标准完成 | 仅报告：受测偏见类型和局部编辑器 |
| [Style-Talker: Finetuning Audio Language Model and Style-Based Text-to-Speech Model for Fast Spoken Dialogue Generation](https://arxiv.org/html/2408.11849v1) | 2024-08-23 | 把当前输入音频直接交给生成，转写与风格可在播放期间补入下一轮；2+2+2=6 | 标准完成 | 仅报告：固定讲话片段/流水线 |
| [Parallel Speculative Decoding with Adaptive Draft Length](https://arxiv.org/html/2408.11850v1) | 2024-08-23 | 首位提前打分可整段跳验；全接受时才保留并发延长草稿供复验；3+2+2=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 跨轮重叠](../../../../books/part-05-inference-system/48-speculative-decoding.md#跨轮重叠与云边协作工作可以提前提交不能提前) |
| [Fast Training Dataset Attribution via In-Context Learning](https://arxiv.org/html/2408.11852v1) | 2024-08-23 | 用已知上下文增删与混合拟合测来源影响代理，比较检索干扰下的稳定性；2+1+2=5 | 标准完成 | 仅报告：不作为真实训练样本归属 |
| [FactorLLM: Factorizing Knowledge via Mixture of Experts for Large Language Models](https://arxiv.org/html/2408.11855v1) | 2024-08-23 | 从已有 dense FFN 划出专家并用先验拟合约束路由，比较稀疏与恢复成本；2+2+2=6 | 标准完成 | 仅报告：小模型的近似切分 |
| [How Susceptible are LLMs to Influence in Prompts?](https://arxiv.org/html/2408.11865v1) | 2024-08-23 | 固定题目而改变外部答案、解释和自报权威，比较采纳偏差；2+1+2=5 | 标准完成 | 仅报告：选择题上的来源标注试验 |
| [Enhance Lifelong Model Editing with Continuous Data-Adapter Association](https://arxiv.org/html/2408.11869v1) | 2024-08-23 | 让同义输入连续选到附近编辑 adapter，并允许对未命中请求走原模型；2+2+2=6 | 标准完成 | 仅报告：编辑序列和路由协议 |
| [PAL: A Variability-Aware Policy for Scheduling ML Workloads in GPU Clusters](https://arxiv.org/html/2408.11919v1) | 2024-08-23 | 按任务对卡速波动的敏感度与节点局部性作联合放置；2+2+2=6 | 标准完成 | 仅报告：测试集群与 trace |
| [Matmul or No Matmal in the Era of 1-bit LLMs](https://arxiv.org/html/2408.11939v1) | 2024-08-23 | 按投影与未改 attention 的模型负载重算低比特收益上界；2+2+2=6 | 标准完成 | 仅报告：周期/访存模型不等实机 |
| [What are the limits of cross-lingual dense passage retrieval for low-resource languages?](https://arxiv.org/html/2408.11942v1) | 2024-08-23 | 把语言对齐后仍低的召回与数据、评价条件同时核对；2+1+2=5 | 标准完成 | 仅报告：Amharic/Khmer 局部反例 |
| [Reasoning and Tools for Human-Level Forecasting](https://arxiv.org/html/2408.12036v1) | 2024-08-23 | 用受时间约束信息和 Brier 分区分工具预测与命中率；2+2+2=6 | 标准完成 | 仅报告：历史样本与工具可获得性 |
| [Virgo: Cluster-level Matrix Unit Integration in GPUs for Scalability and Energy Efficiency](https://arxiv.org/html/2408.12073v1) | 2024-08-23 | 矩阵硬件从每 SIMT core 松绑至 cluster，改变寄存器和共享存储路径；2+2+2=6 | 标准完成 | 仅报告：RTL 与 GEMM 对照 |
| [ConflictBank: A Benchmark for Evaluating the Influence of Knowledge Conflicts in LLM](https://arxiv.org/html/2408.12076v1) | 2024-08-23 | 区分检索证据冲突、参数冲突及两者交互的评价路径；2+2+2=6 | 标准完成 | 仅报告：控制语料与冲突分类 |
| [SPARK: Multi-Vision Sensor Perception and Reasoning Benchmark for Large-scale Vision-Language Models](https://arxiv.org/html/2408.12114v1) | 2024-08-23 | 渲染成图不表示保有来源传感器的知识，分开测感知与语义推理；2+1+2=5 | 标准完成 | 仅报告：多传感器题的受控比较 |
| [Preference-Guided Reflective Sampling for Aligning Language Models](https://arxiv.org/html/2408.12163v1) | 2024-08-23 | 反馈引导候选搜索后再训练，分开采样奖励与后训练收益；2+2+2=6 | 标准完成 | 仅报告：评审、搜索与训练成本 |
| [FIRST: Teach A Reliable Large Language Model Through Efficient Trustworthy Distillation](https://arxiv.org/html/2408.12168v1) | 2024-08-23 | 压缩 teacher token 监督时单独核置信校准而不是只验准确率；2+2+2=6 | 标准完成 | 仅报告：有限词表质量与 OOD 人口 |
| [Transformers are Minimax Optimal Nonparametric In-Context Learners](https://arxiv.org/html/2408.12186v1) | 2024-08-23 | 在非参数回归中拆预训练任务数与 prompt 示例数误差；2+2+2=6 | 标准完成 | 仅报告：函数类、架构与风险假设 |
| [Large Language Models as Foundations for Next-Gen Dense Retrieval: A Comprehensive Empirical Assessment](https://arxiv.org/html/2408.12194v1) | 2024-08-23 | 分开检索种类核通用 LLM backbone 的选择，而非按参数量代所有成绩；2+1+2=5 | 标准完成 | 仅报告：比较含训练语料和规模混杂 |
| [Toward the Evaluation of Large Language Models Considering Score Variance across Instruction Templates](https://arxiv.org/html/2408.12263v1) | 2024-08-23 | 把 instruction 模板作为评价变量并观察模型名次翻转；2+2+2=6 | 标准完成 | 仅报告：限离散答案和模板分布 |
| [Variance reduction of diffusion model's gradients with Taylor approximation-based control variate](https://arxiv.org/html/2408.12270v1) | 2024-08-23 | 让 Taylor 控制变量降低估计噪声，区分方差与更新净成本；2+1+2=5 | 标准完成 | 仅报告：小设定与高维代价 |
| [PolyRouter: A Multi-LLM Querying System](https://arxiv.org/html/2408.12320v1) | 2024-08-23 | 在明确可选模型集合内做请求级质量/时延/费用取舍；2+2+2=6 | 标准完成 | 仅报告：部署工作量、模型篮子和价表会变 |
| [MaVEn: An Effective Multi-granularity Hybrid Visual Encoding Framework for Multimodal Large Language Model](https://arxiv.org/html/2408.12321v1) | 2024-08-23 | 粗离散视觉符号指导细连续 token 的保留预算；2+2+2=6 | 标准完成 | 仅报告：多图数据和选择器条件 |
| [Improving Factuality in Large Language Models via Decoding-Time Hallucinatory and Truthful Comparators](https://arxiv.org/html/2408.12325v1) | 2024-08-23 | 把不同事实任务的比较器引入解码 logits，而不是改目标参数；2+2+2=6 | 标准完成 | 仅报告：受测 QA 及额外模型 |
| [A Comparative Analysis of Faithfulness Metrics and Humans in Citation Evaluation](https://arxiv.org/html/2408.12398v1) | 2024-08-23 | 引用支持从二类变成全/部分/无，自动判据的误差不再等价；2+2+2=6 | 标准完成 | 仅报告：有限语料与人标协议 |
| [CODE: Confident Ordinary Differential Editing](https://arxiv.org/html/2408.12418v1) | 2024-08-23 | 盲退化输入下分离与参考相似、生成先验和弱信任区域；2+1+2=5 | 标准完成 | 仅报告：最佳样本用 GT 选取 |
| [Enhancing Multi-hop Reasoning through Knowledge Erasure in Large Language Model Editing](https://arxiv.org/html/2408.12456v1) | 2024-08-23 | 编辑后单跳正确不证明旧知识不会在多跳路径里重新出现；2+1+2=5 | 标准完成 | 仅报告：GPT-J/GPT-2 XL 与模板 |
| [Not All Samples Should Be Utilized Equally: Towards Understanding and Improving Dataset Distillation](https://arxiv.org/html/2408.12483v1) | 2024-08-23 | 极小样本/类预算下检测匹配目标偏向，再修正生成样本难度；2+1+2=5 | 标准完成 | 仅报告：受测图像数据与匹配方法 |
| [Exploiting Student Parallelism for Low-latency GPU Inference of BERT-like Models in Online Services](https://arxiv.org/html/2408.12526v1) | 2024-08-23 | 把深 BERT 改为浅学生集合，允许突发负载下牺牲少量精度；2+2+2=6 | 标准完成 | 仅报告：分类模型、推理设备和调度 |
| [Show-o: One Single Transformer to Unify Multimodal Understanding and Generation](https://arxiv.org/html/2408.12528v1) | 2024-08-23 | 同一模型依任务角色使用因果文本与图像段内双向遮蔽预测；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 模态读域](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不同模态可以共同去噪但先声明各自的条件读域) |
| [Jamba-1.5: Hybrid Transformer-Mamba Models at Scale](https://arxiv.org/html/2408.12570v1) | 2024-08-23 | 技术报告用相同训练量比较独立与混合 mixer，发现纯 SSM 和带 Attention 的排序可反转；2+2+2=6 | 标准完成 | 仅报告：早先交付与量化说明不重列，保 v1 局部消融 |
| [A Percolation Model of Emergence: Analyzing Transformers Trained on a Formal Language](https://arxiv.org/html/2408.12578v1) | 2024-08-23 | 在可控语法中改变数据结构，以测试能力突变与学习顺序的联系；2+1+2=5 | 标准完成 | 仅报告：两层合成模型 |
| [Real-Time Video Generation with Pyramid Attention Broadcast](https://arxiv.org/html/2408.12588v1) | 2024-08-23 | 按空间/时间/跨模态变化分别缓存 Attention 输出，并连带移除对应重复交换；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 去噪步复用](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置) |
| [Poplar: Efficient Scaling of Distributed DNN Training on Heterogeneous GPU Clusters](https://arxiv.org/html/2408.12596v1) | 2024-08-23 | 用训练状态方案下的每卡容量和时间曲线重算 local batch，而非按峰值 FLOPs 切；2+2+2=6 | 标准完成 | 仅报告：静态试验与阶段标号边界 |
| [The Curious Case of Nonverbal Abstract Reasoning with Multi-Modal Large Language Models v3](https://arxiv.org/html/2401.12117v3) | 2024-08-23 | 重要修订：给定已生成回答，选项提取由首个数字改为最高 logit 的数字 token；不重复评分 | 深入完成 | 仅报告：评分口径改变，不采模型排名 |
| [LLM2Vec: Large Language Models Are Secretly Powerful Text Encoders v2](https://arxiv.org/html/2404.05961v2) | 2024-08-23 | 重要修订：加入 Meta-LLaMA‑3‑8B 及监督/无监督 SimCSE 不同选择结果；不重复评分 | 深入完成 | 仅报告：有限 MTEB 与模型票据 |
| [QuickLLaMA: Query-aware Inference Acceleration for Large Language Models v2](https://arxiv.org/html/2406.07528v2) | 2024-08-23 | 重要修订：加入长输入计时/驻留评估及更长窗对照，拆开容量与有效召回；不重复评分 | 深入完成 | 仅报告：限方法、模型、负载和计时口径 |

## 4. 证据与知识整合

### [Editable Fairness: Fine-Grained Bias Mitigation in Language Models](https://arxiv.org/html/2408.11843v1)

§3–5 用中间层局部校正而非把所有受保护属性上下文做机械等值；BiaScope 区分编辑命中、泛化与无关常识保持。BERT/GPT‑2 的受控题型、保持率和少量下游任务只支持局部取舍，不授权跨人群公平或一般事实保持。

### [Style-Talker: Finetuning Audio Language Model and Style-Based Text-to-Speech Model for Fast Spoken Dialogue Generation](https://arxiv.org/html/2408.11849v1)

方法与 Tables 1、4–5 将带原输入音频的本轮文字/风格生成与下轮需要的 ASR 状态区分，推迟可重叠的转写而非移除 ASR。DailyTalk、指定等长音频与上下文长度、听感 MOS 和系统时延有不同口径，不能推到通用全双工或插话保证。

### [Parallel Speculative Decoding with Adaptive Draft Length](https://arxiv.org/html/2408.11850v1)

§3/图 3、附录 A 的 Alg.2 区分已确认前缀、第一位校验、当前块和按全接受假设延长的下一段。首位拒绝跳过整块核验；当前块有拒绝便废弃其衍生的延长段，全接受也仅继续待验，不能提前提交。§5/Table 3 在所测 CodeLlama、DeepSeek‑Coder 与 Llama 2 配对及 HumanEval、GSM8K 的消融显示两步均有贡献；低接受更利于提前拒绝、高命中更利于续稿是机制解释，不是分层控制结果。独立执行资源、两个模型驻留、作废工作与同步须计；不从附录伪代码外推零长度轮、任意采样等价或生产 SLO。 已按 [Ch48 跨轮重叠](../../../../books/part-05-inference-system/48-speculative-decoding.md#跨轮重叠与云边协作工作可以提前提交不能提前) 吸收该窄机制并保留原路线。

### [Fast Training Dataset Attribution via In-Context Learning](https://arxiv.org/html/2408.11852v1)

方法与 Tables 1、3/Fig.1 对照有无候选文本的响应相似，与混合分解估计的一致性；相关文本、随机检索噪声与基础模型分量可分开解释。这里仅采用普通问答的来源影响评价，提示时可变的响应不是训练成员身份，不能推回未公开训练数据或作个体检测。

### [FactorLLM: Factorizing Knowledge via Mixture of Experts for Large Language Models](https://arxiv.org/html/2408.11855v1)

方法与 Tables 1–2/Figs.3–4 对照 TinyLlama、MobileLlama 的直接分解、不同激活专家数和可训练路由。近似保原能力仍需训练和选择，被剪/改路由的质量变化与 FFN FLOPs 区分，未经真实混合请求测试不保证更低时延。

### [How Susceptible are LLMs to Influence in Prompts?](https://arxiv.org/html/2408.11865v1)

实验用同一道选择题给另一模型的候选答案，分别比较解释及权威/置信标签，Llama、Mixtral、Falcon 受影响的量级并不相同。与解释一并出现的采纳变化大于某些文字标签影响，但模型并不因此识别可信证据；对不可信检索/工具输出只保独立评估必要性。

### [Enhance Lifelong Model Editing with Continuous Data-Adapter Association](https://arxiv.org/html/2408.11869v1)

§3–4/Fig.1/Table 4 用指导 loss 软关联不同输入与多 LoRA，并可在推理时 defer 到冻结模型；以普通负载均衡或移除 guide 作对比。GPT‑2 XL、Llama2‑7B 的顺序编辑和泛化仍受旧 edit 冲突、阈值校准与 adapter 常驻开销约束，不能证明任意增量编辑都被隔离。

### [PAL: A Variability-Aware Policy for Scheduling ML Workloads in GPU Clusters](https://arxiv.org/html/2408.11919v1)

策略与 Table IV/Fig.13 区分实体集群表现和 trace 仿真。预测更易受慢卡拖累的任务优先选较快位置；跨节点放置加通信代价时，紧装基线可能更好。画像范围、GPU/任务混合、通信罚项与复测开销不能搬成其他集群的 SLO。

### [Matmul or No Matmal in the Era of 1-bit LLMs](https://arxiv.org/html/2408.11939v1)

§分析/Figs.5、9 对既有低比特设定用 Amdahl 拆投影与 attention；13 个 GPT/OPT/LLaMA 配置在作者设定的边缘/云端 TPU 阵列模拟中，长序列与模型尺寸改变剩余瓶颈。不是先前构造全程免 matmul 的模型，不从部分投影替换证明 GPU/硬件已消除矩阵乘。

### [What are the limits of cross-lingual dense passage retrieval for low-resource languages?](https://arxiv.org/html/2408.11942v1)

实验 Tables 1–2 用 mDPR/CORA 与 MKQA/AmQA，对比加入 Amharic、Khmer 的 MLM、TLM和 QA 正例对齐；TLM 与 MLM 的受测差额有限，表明增加语言覆盖未自动修复召回。只保两语种与英文支撑材料的反侧，不能当所有低资源语言的上限。

### [Reasoning and Tools for Human-Level Forecasting](https://arxiv.org/html/2408.12036v1)

§4.1/4.2 与 Table 1 以 2024-04-15 采集、随后两周结算的二元问题比较 Brier、阈值 accuracy、普通模型、检索/模拟与组合；集成在选定代理与普通模型上的影响也不同。题目的确定时间、固定可见资料和人群预测口径是对照条件。Appendix A 的泄漏探测不能覆盖所有模型版本或模型调用日期；不推导真实预测任务普遍超人。

### [Virgo: Cluster-level Matrix Unit Integration in GPUs for Scalability and Energy Efficiency](https://arxiv.org/html/2408.12073v1)

体系结构与 Table 3 对比 core-coupled 矩阵单元和 cluster-level 共享执行，负载以多个 GEMM 形状及作者设计代价为准。综合/模拟器中的周期、阵列利用率和功耗估计不等实体 GPU 的 LLM kernel 或服务测量；搬运、布局和共享调度仍收费。

### [ConflictBank: A Benchmark for Evaluating the Influence of Knowledge Conflicts in LLM](https://arxiv.org/html/2408.12076v1)

材料构造与结果段区分外部证据彼此冲突、模型内编码冲突及组合；跨规模家族分别比较时间、语义和误信息条件，不把单一准确率当证据可信度。注入/样本生成和模型原本熟悉度会改变自然频率，不能推成任意冲突都应优先听内部或外部。

### [SPARK: Multi-Vision Sensor Perception and Reasoning Benchmark for Large-scale Vision-Language Models](https://arxiv.org/html/2408.12114v1)

方法及 Table 2 分开测试不同传感器图像内容与来源语义。这里只采用非临床的深度、热图等与 RGB 的对照：图像可见不代表模型理解了物理测量来源。自动题目、图像色板与格式带来额外线索；不采用医疗子集或混合总分，不签发传感可靠性。

### [Preference-Guided Reflective Sampling for Aligning Language Models](https://arxiv.org/html/2408.12163v1)

方法、Figs.5、7 对同类偏好比较随机候选/偏好提示与树式反思搜索，把改写反馈用于择选，不只是增加生成数。Alpaca 切片、少量离线评价与 GPT‑4 judge 指定奖励；分数优势不证明独立人类偏好或固定总调用预算下仍成立。

### [FIRST: Teach A Reliable Large Language Model Through Efficient Trustworthy Distillation](https://arxiv.org/html/2408.12168v1)

§方法/Figs.2、5–6 比较 teacher 前若干高质量 token 的存储与概率质量、以及调平后的蒸馏校准；CSQA/BoolQ 和 Alpaca→OOD 的准确率与 ECE 分开。Top-k 降存储不证明尾部对其他任务无用，平滑在阈值与模型改变后需重校，不给部署真值认证。

### [Transformers are Minimax Optimal Nonparametric In-Context Learners](https://arxiv.org/html/2408.12186v1)

主定理和 §实验/Figs.1–3 分开表示逼近、任务样本量与上下文估计误差；指定函数类、深子网加线性单头 Attention 和经验风险条件才可谈 minimax。合成 wavelet 的有限趋势不证明商业 LLM 或任意自然语言任务的样本最优性。

### [Large Language Models as Foundations for Next-Gen Dense Retrieval: A Comprehensive Empirical Assessment](https://arxiv.org/html/2408.12194v1)

实验把传统 BERT/T5 与 LLM 编码器按域内、域外、长块、带指令等切片，说明 backbone 变化不能只在一个平均榜上解释。长文、零样本、对齐和预训练变量并非所有臂都同算量或同语料；保实测切片，不推出参数增加的因果或免重建索引。

### [Toward the Evaluation of Large Language Models Considering Score Variance across Instruction Templates](https://arxiv.org/html/2408.12263v1)

Figs.2–3 和输出格式约束实验固定英日 NLU 任务，交叉模板与模型对照，改变均值/方差权重会改变排序。正则约束能影响格式符合，不能等同语义更强；Sharpe 惩罚是偏好选择而非统计显著性，也不能代表现实 prompt 分布。

### [Variance reduction of diffusion model's gradients with Taylor approximation-based control variate](https://arxiv.org/html/2408.12270v1)

核心推导把 noisy sample 目标/梯度的 Taylor 近似对应到控制变量，只有可控制的校正项才维持原估计目标。受测低维问题与较大实验比较的是梯度变化、训练代价和收益，协方差复杂且高阶项昂贵；不能由方差降低推出同墙钟训练更快或通用收敛。

### [PolyRouter: A Multi-LLM Querying System](https://arxiv.org/html/2408.12320v1)

方法与评估用路由选择不同专家，与固定专家、随机路由和其他门控对照；命中更便宜模型不等端到端更便宜，增计路由、不可用回退和各域质量。本稿的历史模型和请求混合不提供当前 API 成本、并发 tail 或任意流量最优前沿。

### [MaVEn: An Effective Multi-granularity Hybrid Visual Encoding Framework for Multimodal Large Language Model](https://arxiv.org/html/2408.12321v1)

§机制/Figs.2、5 将语义层视觉符号与连续局部特征分工，后者依据相关性裁剪，不等所有图只用离散 tokenizer。多图对照及模块消融不能把质量全归 token 缩减，仍需标识图像顺序、未选细节和新编码费用；仅保容量/细节取舍。

### [Improving Factuality in Large Language Models via Decoding-Time Hallucinatory and Truthful Comparators](https://arxiv.org/html/2408.12325v1)

方法/Fig.2 与主结果比较真/假事实对照训练的两个 comparator 和 LoRA/MoE 路由，按有限 QA 任务比较 SFT、DPO 型基线与 contrastive decoding。加分减分不是可验证的外部证据，比较器额外前向、模型数据及分布变化都计费，不能签发事实保证。

### [A Comparative Analysis of Faithfulness Metrics and Humans in Citation Evaluation](https://arxiv.org/html/2408.12398v1)

方法与分类/相关/检索对照分别测全、部分、无支持；某指标在过滤“无支持”较好，仍会误判混合或部分支持，不能用一个分数代所有用途。人标与材料粒度、模型及任务变化会重设阈值；只保三路诊断，不把引用出现等同事实审核通过。

### [CODE: Confident Ordinary Differential Editing](https://arxiv.org/html/2408.12418v1)

方法把概率流 ODE 中的先验引导与基于置信范围的像素约束分开，实验对 SDEdit 及不同退化类型；一部分 PSNR 对照用真值挑最好样本，不是目盲线上输入可用的选择器。保留受测退化和额外采样费用，不能从更贴原图保证真实细节恢复。

### [Enhancing Multi-hop Reasoning through Knowledge Erasure in Large Language Model Editing](https://arxiv.org/html/2408.12456v1)

机制与 Fig.5 分别测旧答案干扰和联合 erasure/injection 的 rank‑one 编辑；GPT‑J/GPT‑2 XL 与 ROME/MEMIT 等比较支持局部多跳反侧。并不证明旧知识全删、独立事实无误或编辑可以代版本化数据；不扩写注入步骤为安全用途。

### [Not All Samples Should Be Utilized Equally: Towards Understanding and Improving Dataset Distillation](https://arxiv.org/html/2408.12483v1)

理论与 Fig.3 的梯度范数/验证损失相关性、比较不同 IPC 的图像蒸馏任务共同限定难度解释。低 IPC 优先较易样本并不证明所有数据阶段都应丢困难样本，模型、teacher 状态、稀有类别与合成成本仍要复核。

### [Exploiting Student Parallelism for Low-latency GPU Inference of BERT-like Models in Online Services](https://arxiv.org/html/2408.12526v1)

方法与 Table 4 把 boosting/stacking 蒸馏得出的串行深度缩短、并行执行和动态删学生分别看。突发时较少 student 是不同质量工作点，模型组合训练和同时驻留均收费；受测 BERT 判别语义不能证明生成 decoder 无损、同资源或任意 tail 改善。

### [Show-o: One Single Transformer to Unify Multimodal Understanding and Generation](https://arxiv.org/html/2408.12528v1)

§3/Figs.3、5 把 MAGVIT‑v2 离散码与文本放入按任务标识的序列；文本因果、同一图像段内部可共同读取，按格式读取在先条件。分别使用 next-token 与 masked-token 目标，区别于全 AR。§4.1/4.5–4.6 的 Phi‑1.5、LLaVA 同规模对照、视觉表示与预训消融没有让所有理解/生成分项占优；少量交错关键帧不是视频动力学保证。作者仓记录 08‑23 推理代码，后续训练代码和新版本不回填。 已按 [Ch24 模态读域](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不同模态可以共同去噪但先声明各自的条件读域) 吸收该窄机制并保留原路线。

### [Jamba-1.5: Hybrid Transformer-Mamba Models at Scale](https://arxiv.org/html/2408.12570v1)

AI21 的模型发布在 08‑22 09:00 ET（当日 21:00 BJT）；可见发布页已说清 INT8 权重与 fused kernel 内恢复 BF16，不把这条机制当 08‑23 新发明。当窗精确 v1 §2/Fig.1 在 350M、1.3B 两档同 100B 训练 tokens 下比较两种 Mamba 及其 Attention 混合，纯 Mamba‑2 的相对优势在混合组不延续；用于解释组件的单独排名不是组合的保证，不证明任意层配比或更大模型的次序。§3/Fig.2 是另一组量化实验，不能把其 A100/H100 工作点和上述训练对照互换，也不重记权重发布或通用长窗能力。当前发布页链接技术稿不足以反推初版当时已可取到同份正文。

### [A Percolation Model of Emergence: Analyzing Transformers Trained on a Formal Language](https://arxiv.org/html/2408.12578v1)

实验 Fig.2–3 设置 PCFG、实体属性约束和两层 Transformer，比较自由生成、重排和条件生成随训练的秩序；渗流图模型可解释受控语法阈值变化，不证明真实模型必然存在全局突变或可据此定规模。

### [Real-Time Video Generation with Pyramid Attention Broadcast](https://arxiv.org/html/2408.12588v1)

§2.2–2.4/Figs.5–6 在较稳定去噪阶段对不同 Attention 设独立刷新间隔，复用最后一次整份输出，而非 KV 不变；跳过时间模块的那些步可免该模块序列并行交换，刷新和其他通信仍在。§3.3/Table 2/Fig.8 的 H100、FlashAttention、Open‑Sora 480p 短视频消融显示更激进刷新间隔使质量退步。作者在 Open‑Sora/Plan、Latte 三个模型的更大分辨率结果不授通用实时，模型、采样路径与硬件变化须重验。 已按 [Ch24 去噪步复用](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置) 吸收该窄机制并保留原路线。

### [Poplar: Efficient Scaling of Distributed DNN Training on Heterogeneous GPU Clusters](https://arxiv.org/html/2408.12596v1)

Method 的 Algo.1 和插值曲线先量每卡可行 batch 及算时，再按同步/通信条件搜索分配。WikiText‑2、三组异构 GPU、每组 50 iteration 的同平台对照仍有通信导致加卡收益不足；v1 文本把 ZeRO‑2 同时列入两类讨论，不补造通用阶段实施。Ch36 已有异构负载/状态分责与全局权重原理，原稿不验证新归约/数值合同。

### [The Curious Case of Nonverbal Abstract Reasoning with Multi-Modal Large Language Models v3](https://arxiv.org/html/2401.12117v3)

v2 §4.1 已用实际生成中最早出现的数字选择选项，并有随机与多数选项基线。v3 同节改成选生成回答中 logit 最大的数字 token，调整 Table 1 的汇总；早稿已有的多数基线不算新增。两个读法对含多个数字的回答定义了不同的评价对象，受提示、接口是否能给 logits 和候选格式限制。只保评分协议差额，不据此证明抽象推理提高。

### [LLM2Vec: Large Language Models Are Secretly Powerful Text Encoders v2](https://arxiv.org/html/2404.05961v2)

v1 已提出双向 mask→MNTP→SimCSE。v2 的 Tables 1–2 加 Llama‑3‑8B，对无监督、之后加入任务监督的口径单独核：MTEB 下无监督附加训练的收益不等加入任务训练之后的最优选择。模型、pooling 与训练数据未配平到所有比较，不宣称单独关闭因果掩码就得到等价通用检索。

### [QuickLLaMA: Query-aware Inference Acceleration for Large Language Models v2](https://arxiv.org/html/2406.07528v2)

v1 已有 query-aware blocks 和 long-context 检索；v2 §4.3 Time and Memory Consumption 与长任务图表分开长度、驻留、墙钟和回读，加入更长窗 LLaMA 对照。正文与图注的编号交叉引用有差异，按子图含义识别，不抽取倍率。不能把 query 选块后的局部成功推到任意查询；复杂文档有限窗口会丢信息，跨设备比较也不能作同资源 SLO。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- Anthropic 与 DeepMind/Google 缺可定位 08-23 的完整官方研究切片；只在拿到该日作者原稿、官方日目录或可定位的原始分页时重开各自来源。邻界 Blog、服务版本或搜索无命中不能代替。
- 缺 Z.ai、ERNIE 目标日「查看更多」后的官方历史目录；Seed 缺能解释旧 API 47/52 差额的原页、MiniMax 缺带日期的中英原目录。找到具名原始档或完整页才只重开受影响入口，不将已辨认的 arXiv 作者稿倒填成整站恢复。
- 用户暂停的混元及不可分割材料、指定 OpenReview `FDruZlKWUb` 与替代路径继续暂停；AI for Science 仍不在本项目阶段。

## 6. 复核

复核者：Codex 主审（独立于本日报作者）
结论：通过

核对 14 个日源及 AI21 具名线索；以周五原榜逐项对上 36 个最终家族和精确版本，定点复读其机制、对照、边界及三处书稿。复核将 Sapiens 的人体专域训练移出候选；Jamba 只保报告新增消融，不重列早期量化机制；非语言推理 v3 改写为选项提取规则变化，SPARK 不采用医学子集或混合总分。另检查修订、撤回、安全及分层排除样本，未重扫宽榜、其他日期或暂停入口。三处书稿均确认具体文本和相邻论证，PEARL 的高低接受率解释不写成分层实验事实。V3、链接与空白检查通过。
