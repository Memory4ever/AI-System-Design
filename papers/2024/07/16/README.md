# Daily Research — 2024-07-16

**规范：** V3
**窗口：** 2024-07-15 ～ 2024-07-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:00:10+08:00

## 1. 结论

同一个受限策略集合里，即使奖励已知、两个目标各自求到最优，DPO 与 reward 加 KL 仍可能选出不同策略；已将这条边界整合到 [TRAIN-DPO](../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略)。数据与执行侧则有两类相似的混淆：pack 更多样本不等于 attention 与 loss 边界仍正确，少读 prompt tokens 也不等于总请求更便宜或保住了证据。弹性通信原型显示可隔离某个通信组，但没有证明在途模型请求可以无损恢复。

原始 CS 公告 324 New、47 Cross、255 Replacement（原表条目数，未跨类去重，后者不是新稿）。有界题摘及版本筛选后保留 30 个唯一家族：24 首次论文/报告、6 重要修订；19 项标准审阅、11 项深入审阅。Ch34 一处整合通过写后复核，2 项已有覆盖，27 项仅报告。未复现实验或核验公开实现；独立验收见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按北京日核 7 月 10/17/18 日近邻；[Prover-Verifier Games](https://openai.com/index/prover-verifier-games-improve-legibility/)原发布另日 | 已检查 | 现存 RSS 未见本窗可核技术事件，不是历年档案完备保证 |
| SRC-ANTHROPIC | [官方 News](https://www.anthropic.com/news) 及 7 月 15 日模型、训练、Agent 定点查询；对照 7 月 9/11/16 日日期近邻 | 已检查 | 现存入口未见本窗独立新技术正文 |
| SRC-GOOGLE-AI | [Google Research 7 月月档](https://research.google/blog/2024/07/)、[DeepMind News](https://deepmind.google/blog/page/9/)及目标日定点；论文作者原文按 arXiv 同家族 | 已检查 | 现存 Blog 不等完整出版物索引；7 月 19 日 ICML 预告不算本日 |
| SRC-META-AI | [FAIR 6 月技术发布](https://ai.meta.com/blog/meta-fair-research-new-releases/)与 [Llama 3 7 月技术报告](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)，官方域目标日主题定点 | 受阻 | 未恢复本窗独立历史出版目录 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)近邻为 6 月 7 日与 8 月 8 日 | 已检查 | 未见本窗在该入口可核技术事件 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)止于窗口近邻 7 月 24/25 日及[组织项目](https://github.com/deepseek-ai) | 受阻 | 现存更新与项目回指不覆盖 7 月 15 日完整技术正文 |
| SRC-MOONSHOT | [官方 Kimi changelog](https://platform.kimi.com/blog/posts/changelog)七月 1/10/31 日和 [MoonshotAI](https://github.com/MoonshotAI)原始项目 | 受阻 | 不用 API changelog 代替本窗全部技术内容 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停，包含不可拆分的其他发现路径 | 受阻 | 未访问，不记零命中；仅用户恢复才重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)及 GLM/推理/训练 7 月 15 日定点 | 受阻 | 现存静态入口未恢复本窗完整目录 |
| SRC-BYTEDANCE-SEED | [技术论文](https://seed.bytedance.com/en/public_papers) 2024 年接口页 0/20/40 读至末页；[技术 Blog](https://seed.bytedance.com/en/research)滚至现存 10 月边界 | 受阻 | 论文目录未见 7 月 15 日独立正文，技术 Blog 七月切片未恢复 |
| SRC-BAIDU-ERNIE | [官方 ERNIE 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)七月边界、技术博客目标日定点 | 受阻 | 文档不等本窗完整技术 Blog |
| SRC-XIAOMI-MIMO | [首代官方项目](https://github.com/XiaomiMiMo/MiMo)晚于目标窗 | 不适用 | 无 |
| SRC-MINIMAX | [英文技术 Blog](https://www.minimax.io/blog)、[中文技术 Blog](https://www.minimaxi.com/blog)和[可核近邻](https://www.minimax.io/news/3-billion-interactions) | 受阻 | 七月技术档案未恢复 |
| SRC-ARXIV | [当日 CS new 原公告](https://web.archive.org/web/20240715013713id_/https://arxiv.org/list/cs/new)三段全部显示；按主线词族、相关标题与实际重要修订，见[主题与停点](../_sources/daily-20240716/DISCOVERY.md) | 已检查 | 覆盖限定主题而非逐项关闭 626 条或声称无遗漏 |
| 表外：[H2O.ai](https://h2o.ai/company/press-media/2024/h2o-announces-the-launch-of-danube3-series/) | 由 Danube3 论文回查公告、目录和权重项目；技术报告、新闻、artifact 为不同事件 | 已检查 | 厂商发布页显示 7 月 17 日，7 月 15 日的媒体项不证明权重当日首公开；报告由本窗 arXiv 原公告单独核日 |
| 表外：[Hugging Face](https://huggingface.co/blog/smollm) | SmolLM 由具名线索回查作者 Blog、仓库 API 和 commit | 受阻 | 正文 7 月 16 日；本窗内元数据不能证明独立 artifact 当时已公开，隔离见 §5 |

其余按需入口未见本窗新会议出版批次或足以触发的独立发布事件。Bifurcated Attention 只复核当日 arXiv v2 的新对照，不扩扫会议；指定 OpenReview 条目及替代路径不使用。未扫描周频来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Model Surgery: Modulating LLM's Behavior Via Simple Parameter Editing](https://arxiv.org/html/2407.08770v1) | 2024-07-15 | 将局部安全行为干预与一般能力保持分开验证；2 + 1 + 2 = 5 | 深入完成 | 仅报告：历史模型的防守条件，不给操作步骤或普遍保障 |
| [MAGNET: Improving the Multilingual Fairness of Language Models with Adaptive Gradient-Based Tokenization](https://arxiv.org/pdf/2407.08818v1) | 2024-07-15 | 从统一边界先验改成按文字系统路由的字节池化，不能只比较平均压缩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单文字系统序列与受测语言 |
| [Evaluating Nuanced Bias in Large Language Model Free Response Answers](https://arxiv.org/html/2407.08842v1) | 2024-07-15 | 自由回答的隐含判断和错误的标注假设不能由选项分数代测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限人评与 BBQ 任务切片 |
| [Automatic Pruning of Fine-tuning Datasets for Transformer-based Language Models](https://arxiv.org/html/2407.08887v1) | 2024-07-15 | 用跨种子/全 epoch 的可学性而非送入固定保留率，显式比较后期才学会的样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：子集费用不含六次完整打分训练 |
| [Characterizing Prompt Compression Methods for Long Context Inference](https://arxiv.org/html/2407.08892v1) | 2024-07-15 | 同协议下抽取可胜 token 剪枝，问答与摘要反应不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩策略比较，不是固定默认值 |
| [TensorTEE: Unifying Heterogeneous TEE Granularity for Efficient Secure Collaborative Tensor Computing](https://arxiv.org/html/2407.08903v1) | 2024-07-15 | 让异构计算与完整性验证共享张量粒度，分离保护边界与成本；2 + 2 + 2 = 6 | 深入完成 | 仅报告：模拟结果与有限威胁模型 |
| [Your Diffusion Model is Secretly a Noise Classifier and Benefits from Contrastive Training](https://arxiv.org/html/2407.08946v1) | 2024-07-15 | 将并行轨迹状态偏离训练分布的误差交给额外噪声级目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定采样器/图像分布，非普遍步数或速度保证 |
| [Enabling Elastic Model Serving with MultiWorld](https://arxiv.org/html/2407.08980v1) | 2024-07-15 | 通信组分开建连和恢复，不一定重启所有 peer；2 + 2 + 2 = 6 | 标准完成 | 仅报告：通信微基准，未验证模型请求恢复 |
| [CompAct: Compressing Retrieved Documents Actively for Question Answering](https://arxiv.org/html/2407.09014v1) | 2024-07-15 | 逐段携带问题条件下的摘要状态，并判断是否读下一段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 QA，不认证停读或压缩证据无损 |
| [Refusing Safe Prompts for Multi-modal Large Language Models](https://arxiv.org/html/2407.09050v1#S6) | 2024-07-15 | 安全门误拒与干净输入效用必须分验；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防守评价反例，不记录诱导机制 |
| [New Desiderata for Direct Preference Optimization](https://arxiv.org/html/2407.09072v1) | 2024-07-15 | 同一受限策略集上的最优解可分叉，不只是没有训到理想解；3 + 1 + 3 = 7 | 深入完成 | 整合：`TRAIN-DPO` [Ch34：KL-constrained 最优策略](../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略) |
| [On the Role of Discrete Tokenization in Visual Representation Learning](https://arxiv.org/html/2407.09087v1) | 2024-07-15 | 离散目标的类别分组决定遮蔽训练能合并哪些样本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：没有迁移成通用视觉 codec 选择 |
| [On Exact Bit-level Reversible Transformers Without Changing Architectures](https://arxiv.org/html/2407.09093v1) | 2024-07-15 | 区分数学可逆与定点激活的 bit-level 可逆，后者需 side info；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型对照、未给实际大模型显存收益 |
| [Enhancing Training Efficiency Using Packing with Flash Attention](https://arxiv.org/html/2407.09105v1) | 2024-07-15 | 行内样本边界同时驱动 variable-length attention 与 loss mask；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27：Tokenizer、切分与 Packing 的边界](../../../../books/part-04-training-system/27-data.md#tokenizer切分与-packing-的边界) |
| [Refuse Whenever You Feel Unsafe: Improving Safety in LLMs via Decoupled Refusal Training](https://arxiv.org/html/2407.09121v1#S3) | 2024-07-15 | 把生成中途才应终止与起首拒绝拆成不同监督及验收条件；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防守结果、无绕过复现或普遍安全保证 |
| [Stepwise Verification and Remediation of Student Reasoning Errors with Large Language Model Tutors](https://arxiv.org/html/2407.09136v1) | 2024-07-15 | 首错定位有独立标签和性能，不能用反馈流畅度替代 verifier；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学推导/辅导协议，不授任意推理验证 |
| [Context Embeddings for Efficient Answer Generation in RAG](https://arxiv.org/html/2407.09252v1) | 2024-07-15 | 文段表示先离线压缩，由适配 reader 消费，质量与在线/离线成本分别付费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定 QA 查询与固定 encoder/reader |
| [H2O-Danube3 Technical Report](https://arxiv.org/html/2407.09276v1) | 2024-07-15 | 同 checkpoint 多个量化工作点揭示体积与质量非线性边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：版本和评估依赖，未测手机 TTFT/能耗 |
| [Transformer Layers as Painters](https://arxiv.org/html/2407.09298v1) | 2024-07-15 | 冻结模型上直接跳层、重排和并行并非同一种介入，脆弱性随任务变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：性能不外推、未测系统加速 |
| [HiPPO-Prophecy: State-Space Models can Provably Learn Dynamical Systems in Context](https://arxiv.org/html/2407.09375v1) | 2024-07-15 | 构造确定性读口估计平滑连续输入导数，说明有限状态下何种预测可证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：光滑单变量与构造参数，不归因 Mamba 通用 ICL |
| [Mitigating Entity-Level Hallucination in Large Language Models](https://arxiv.org/html/2407.09417v1) | 2024-07-15 | 把生成时的风险信号、是否检索和取回后重写分开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限实体评测与检索调用数，不是事实保证 |
| [MUSCLE: A Model Update Strategy for Compatible LLM Evolution](https://arxiv.org/html/2407.09435v1) | 2024-07-15 | 以同例配对退化替代仅看均分，并测兼容 adapter 的反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Human-like Episodic Memory for Infinite Context LLMs](https://arxiv.org/html/2407.09450v1) | 2024-07-15 | 当长历史改用可寻址 KV，索引的读取单位不必是固定块；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定窗口与基准上的质量证据 |
| [Weight Block Sparsity: Training, Compilation, and AI Engine Accelerators](https://arxiv.org/html/2407.09453v1) | 2024-07-15 | 零权重块只有与布局、分割和硬件匹配才成为可跳过工作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：卷积与 AIE2 原型估计，不当作 LLM 实测 |
| [Instruction Tuning for Secure Code Generation](https://arxiv.org/html/2402.09497v2#S6.SS2) | 2024-07-15 | v2 重要修订：新加训练未覆盖缺陷类的防守泛化反侧；不重复评分 | 深入完成 | 仅报告：受测训练/评价人口；不给漏洞复现或修复保证 |
| [Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models](https://arxiv.org/html/2402.19449v2) | 2024-07-15 | v2 重要修订：加入近等样本数 balanced/long-tail 视觉对照检验混杂；不重复评分 | 深入完成 | 仅报告：本修订是独立干预对照，不重采原机制 |
| [Bifurcated Attention: Accelerating Massively Parallel Decoding with Shared Prefixes in LLMs](https://arxiv.org/html/2403.08845v2#S5.SS3) | 2024-07-15 | v2 重要修订：新增 torch.compile 路径和小 batch 反侧；不重复评分 | 深入完成 | 仅报告：指定 GPT-Fast 样本负载，不是线上 SLO |
| [vAttention: Dynamic Memory Management for Serving LLMs without PagedAttention](https://arxiv.org/html/2405.04437v2#S6.SS3) | 2024-07-15 | v2 重要修订：动态映射/paged kernel 同框架的端到端静态 trace 敏感性；不重复评分 | 深入完成 | 仅报告：不同 prefill/decode 配比与页大小对照 |
| [Improving Alignment and Robustness with Circuit Breakers](https://arxiv.org/html/2406.04313v4) | 2024-07-15 | v4 重要修订：补通用能力分项并改动部分防守比较口径；不重复评分 | 深入完成 | 仅报告：更新证据范围，不给通用防守保证 |
| [On scalable oversight with weak LLMs judging strong LLMs](https://arxiv.org/html/2407.04622v2) | 2024-07-15 | v2 重要修订：修 Fig.3 并加 assigned/open 对照揭示选题/真值条件混杂；不重复评分 | 深入完成 | 仅报告：固定阅读型任务的评价边界 |

## 4. 证据与知识整合

首次稿按原公告定位 v1（含 PDF 回退），替换稿只采用当日具体修订。下列训练或推理性能是作者结果。未披露的硬件、精度、输出长度、并发、SLO 记为 Not Disclosed；纯理论/任务质量实验不以在线 SLO 评价。

### [Model Surgery: Modulating LLM's Behavior Via Simple Parameter Editing](https://arxiv.org/html/2407.08770v1)

§4.1/Tbl.2 在 LLaMA2-7B 上将毒性与常识、数学等能力同时评价，§4.6 将定位过的子集与随机对照分开。支持特定行为读数可以在这批模型上与通用能力分开调节；毒性判分器和有限测例不支持真实部署安全、广泛鲁棒性或任何绕过能力。只保留防守侧结果。

### [MAGNET: Improving the Multilingual Fairness of Language Models with Adaptive Gradient-Based Tokenization](https://arxiv.org/pdf/2407.08818v1)

§2.2/3–5：输入为字节，按每串唯一 script 路由内部边界预测器，书写系统各有压缩先验，分组 pooling 后走共享 Transformer。九种语言/三组、OSCAR 训练，对比 byte-only 和单 DTP。Tbl.2 的最佳配置随任务变，XNLI/XQuAD 与 byte-only 接近，不是所有多语任务都更好；文字系统标签、混写、空格分词的口径限制部署推断，不把序列变短当公平或真实服务计费证明。

### [Evaluating Nuanced Bias in Large Language Model Free Response Answers](https://arxiv.org/html/2407.08842v1)

§3–4 用成对替换姓名的近邻上下文生成，再对非显然中立答复做人评；§5/Tbls.3–6 还发现专家不赞成某些基准预设答案或认为条件可对应多个刻板印象。这些反例支持「开放生成的隐含判断」与「选项的对错」应分验，不支持对所有群体的稳定偏差估计、自动筛选器的无假阴性或专家标签即真值。

### [Automatic Pruning of Fine-tuning Datasets for Transformer-based Language Models](https://arxiv.org/html/2407.08887v1)

§3.1–2 按训练中所有 epoch 是否分类正确对六种初始化汇总，不同于后来才正确且未遗忘也获得信用；§4.1–3 对 OPT-350M/RoBERTa-Large 在 5 项任务测试同子集体量的随机/高变化样本、及不同计分定义。三次续跑种子平均不掩盖随机近似结果；更小子集可维持验证分数，但事前六次全训练和每模型/任务重算仍计费，不能用数据行数证明净省算或扩展到生成 SFT。

### [Characterizing Prompt Compression Methods for Long Context Inference](https://arxiv.org/html/2407.08892v1)

§3.2/4.1–4.2/Fig.4 在 GPT-3.5-Turbo-0613、Mixtral 8×7B、DBRX Instruct 的指定配置分比抽取、摘要生成及 token 剪枝；GPT-3.5 是三次试验均值。问答等含明显相关段落的任务中，简单抽取经常更稳，摘要增益却有限；进一步剪 token 可退步，query 可见性与 chunk 粒度改变比较。压缩比/任务指标不是包含索引、压缩器和实际请求的同质量端到端性能。

### [TensorTEE: Unifying Heterogeneous TEE Granularity for Efficient Secure Collaborative Tensor Computing](https://arxiv.org/html/2407.08903v1)

§2.4/4 的防守设计让 CPU/NPU 的保护元数据与跨设备张量交接使用同一粒度；减少细粒度元数据往返，但完整性责任仍需在规定边界闭合。§5–6/Figs.16–17 用 Gem5、周期级 NPU/Ramulator 模拟和测得链路校准，比较无保护、SGX-like+MGX-like 与张量方案。约 117M～7B 模型的 batch 依规模变化（Tbl.2 为 60～2）；研究不覆盖某些旁路，不是实芯片部署证明或普适开销。仅留保护假设、模拟比较和防守验收界限。

### [Your Diffusion Model is Secretly a Noise Classifier and Benefits from Contrastive Training](https://arxiv.org/html/2407.08946v1)

§3–4 利用去噪器导出的噪声分布区分信号增加训练约束，针对并行求解早期把整条轨迹放在训练分布之外的问题。§5/Figs.3–6/Tbls.2–3 比较标准目标与对比目标、原 DDPM/EDM 采样配置：二维 Dino 的 Picard 收敛和用滑窗的 CIFAR-10/FFHQ/AFHQv2 不能合并成同一个速度；真实数据报告三组种子的 FID，增加 NFE 也可能恶化原模型。控制之外仍需训练/微调与轨迹内存，非扩散视频、任意并行器或线上推理保证。

### [Enabling Elastic Model Serving with MultiWorld](https://arxiv.org/html/2407.08980v1)

§3 将 communicator 状态和故障生命周期按 world 分开，leader 可同时加入多个组，非阻塞交接与独立故障判断使健康通信有机会继续。§4 用两台 p3.8xlarge（各 4×V100/NVLink，跨机 10 Gbps）、NCCL/vanilla PyTorch 和多进程 IPC 对照；实验为消息与 4 KB～4 MB 张量，不是线上模型。Fig.5 加入新组没有阻断旧传输的稳定段，Fig.7 多发送者大多损失 1.4–4.3%，最坏 14.6%；不同传输场景不能平均成服务吞吐。没有证明全体 collective 可自由缩容、KV/生成序号转移、故障请求重放、训练状态恢复或 SLO。

### [CompAct: Compressing Retrieved Documents Actively for Question Answering](https://arxiv.org/html/2407.09014v1)

§3.1–2/Fig.2 用上一段摘要和下一组文档更新问题条件摘要，生成的完成判断可停读；不会保留每个原始中间证据。§4–5 比对 raw/gold/RECOMP，HotpotQA 的 Contriever/BM25 与若干 reader 有支持；NQ/TriviaQA 对强 reader 有反侧。压缩率只计 reader 输入，遗漏会累积，检索和逐段模型调用也付费；没有证明任意排序、复杂证据或端到端服务的更低成本。

### [Refusing Safe Prompts for Multi-modal Large Language Models](https://arxiv.org/html/2407.09050v1#S6)

v1 §6/Figs.17–19 单独衡量安全任务的误拒、干净图像 VQA 正确率以及防守增费。在 LLaVA-1.5/VQAv2 的作者干预中，若干预处理与训练型防守在缓解误拒时损失效用或时延，不能以单一通过率批准发布。有限模型、数据与对照不能验证当前任意接口；此处不采用诱导、规避或复现细节。

### [New Desiderata for Direct Preference Optimization](https://arxiv.org/html/2407.09072v1)

§3.1–2 将原策略已经在最优处的题、需改进的题以及最优偏好分布与其 mode 区别开；全支持的 Bradley–Terry 概率、理想 minimizer 与有限硬标签不能混用。§3.3 Theorem 3/附录 E.5 与 §5 Fig.3（右）给同一受限集合上 RLHF（真 reward 加 KL）和 DPO 的最优解可不同的反例。§4 的 TYPO 路径与 Pythia-2.8B/HH 有限对照不构成训练或部署保证。只将受限目标的分叉整合到 [Ch34](../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略) 的闭式解之后、成对参数化之前，保留无约束推导及 DPO 作为独立训练目标的理由；已独立验实际写入。

### [On the Role of Discrete Tokenization in Visual Representation Learning](https://arxiv.org/html/2407.09087v1)

§2.2 的两类重叠 patch toy model 与 Theorem 1 在两视图同真类等条件下，区分同类等价分组和混类目标；TCAS 以 patch 词袋作近似，需要标签而非通用无监督选择。§4 Tbls.3–4 在 ImageNet-100/1K 的 ViT 比较 pixel/DINO 聚类与连续目标，DINO 组的线性探测和微调增益大小不同，K 和训练 epoch 也改变结果。类别可分、聚类代价与视觉特征源都不自动适用于生成或多模态 codec。

### [On Exact Bit-level Reversible Transformers Without Changing Architectures](https://arxiv.org/html/2407.09093v1)

§4.2–4.3/Fig.1：理论反解用相邻两个状态，普通浮点舍入与数值误差仍会破坏逐位恢复；按格量化和逐块 side info 才支撑其精确反演条件。训练的随机 γ 与推理取均值为零是不同图；后者仍有 activation quantization。§5 ViT-small、OpenWebText 子集 nano-GPT2 的训练更慢而验证略变好，无法将正则影响与真实大型训练的重算、side info 和显存总账混为一谈。

### [Enhancing Training Efficiency Using Packing with Flash Attention](https://arxiv.org/html/2407.09105v1)

§3.1/3.4–5 的 collator 输出拼接 token、重置 position IDs 和边界首 label 的 ignore；改动的 FlashAttention 路径用 position 边界重建累计长度，单独重置位置不等于隔离注意力。§4 Tbls.2–3 用单 8×A100 80GB、FSDP、梯度累积 2、每卡 mini-batch 4、max len 4096、单 epoch，对照 padding、无 position 的 packing 和两种正确边界 packing。离线最大 packing 虽可能更快但优化步数更少，VLoss 不必更好；FLAN 与 OrcaMath 的长度分布不同。[Ch27](../../../../books/part-04-training-system/27-data.md#tokenizer切分与-packing-的边界) 已明确 EOS/position/attention/loss 边界并说明跨样本读取和 label 泄漏，本文是实测例不是另一条 owner。

### [Refuse Whenever You Feel Unsafe: Improving Safety in LLMs via Decoupled Refusal Training](https://arxiv.org/html/2407.09121v1#S3)

§2–3 的可采用判断是：拒绝监督不能只在回答开头验收，生成继续后也应有转入安全终止的读数。Tbl.4/Figs.4–5 对比组件去除、相同数据 DPO 的部分设置，并报告 Llama 3/Mistral 系列的防守与 helpfulness 对照；后段出现拒绝词不证明此前没有有害内容，不代表任意语言、工具和部署模式已防守。仅采用防守侧验收条件，不保留触发样本、被测绕过或操作流程。

### [Stepwise Verification and Remediation of Student Reasoning Errors with Large Language Model Tutors](https://arxiv.org/html/2407.09136v1)

§4–6 先用教师标过的首错步骤和独立 F1 测 verifier，再比较直接产出反馈、粗分类、详细错因或对齐具体步骤。Tbls.1–3 的模型和四位专家评价将定向性、正确性、是否直接给解区分开；提示与微调的预算不同，定位准确也不必保证下一轮解决。不直接迁移到其它推理、人群或工具调用。

### [Context Embeddings for Efficient Answer Generation in RAG](https://arxiv.org/html/2407.09252v1)

§3/5 使 reader 消费压缩 embedding 而非可读原文，学习式编码、投影和适配 reader 不能从检索成功中省略。Tbl.2 对比未压缩 RAG，压缩 4× 和 128× 时平均 EM 分别下降约 4 和 10 点。Tbls.3–4：NQ、Mistral-7B-v0.2、单 A100 40GB、FP16、batch 16、128× 压缩的裸 forward 相对未压缩对照为 5.69×，统一输入/输出长度及服务 SLO 未披露；A100 80GB 的离线语料压缩另计。既有文本压缩器通常不训 decoder，零样本/微调不等价；这些读数不批准更低端到端 P95 或可核引用。

### [H2O-Danube3 Technical Report](https://arxiv.org/html/2407.09276v1)

§3–4 披露 500M/4B、8 个 KV heads 与分三段改变网页数据配比，但没用单因素对照分离 GQA、数据混合与规模。§6 Tbl.7 的同 4B-Chat/GGUF 对照才是本次采用命题：F16/Q4_K_M/Q3_K_M 分别为 7.92/2.39/1.94 GB，MT-Bench 为 6.43/6.31/5.87，WikiText-2 PPL 也从 6.17 升至 6.37/6.99。文件大小不是手机驻留；未测手机 TTFT 或能耗，也不能跨量化方法将 bit 数当作质量充分条件。新闻和权重不重复计数。

### [Transformer Layers as Painters](https://arxiv.org/html/2407.09298v1)

§2–3/Figs.4/6–8 冻结 Llama2-7B 与 BERT-Large，对同模型跳过、倒序/随机重排和同输入并行取均值；随机排序 10 个种子。中间层可共享近似可读表示，不等于做相同函数；GSM8K 等推理的退化显著不同于若干语义任务。实际设备上额外复制、并行资源或 TTFT 未测，不把减少依赖深度直接当作延迟收益。

### [HiPPO-Prophecy: State-Space Models can Provably Learn Dynamical Systems in Context](https://arxiv.org/html/2407.09375v1)

§3 Prop.1–2/Thm.1 将 HiPPO 系数变成导数读口，再双线性离散化做一步预测。特定 FouT 构造且输入有有界 k 阶导数（k≥3）时，连续导数误差按 `O(L / N^(k−2))` 给界；它不是任意离散 rollout 的误差界。§4 Fig.1 的改造 Van der Pol、带限/滤波噪声显示高频、曲率和增大 hidden size 后的起始振荡；有额外学习的初始化比较也不同于固定构造。未验证训练所得 SSM 普遍采用此机制、语言 ICL 或真实世界多步控制。

### [Mitigating Entity-Level Hallucination in Large Language Models](https://arxiv.org/html/2407.09417v1)

§3 的实体风险代理只决定是否用外部证据再生成；§4–5 把 WikiBio AUC、QA 正确率与检索次数分开，和一次检索、每句重检、token-trigger 比。Tbls.5–6 的阈值变化与 NQ/2Wiki/StrategyQA 表明平均调用数不同，2Wiki 并非少于一次检索；词面概率、Wikipedia BM25 召回及输出解析有局限，调用次数也不计检测、检索等待和重生成的总延迟。

### [MUSCLE: A Model Update Strategy for Compatible LLM Evolution](https://arxiv.org/html/2407.09435v1)

§3 用同样本划分旧对新错，和总准确率净增分开；连续变化版另按分数差/阈值切分。§4–6/Tbls.3–4 将新 adapter 与兼容训练后的 adapter 比较：HellaSwag Llama1→2 例下降 4.17 个百分点（相对约 40.6%），Phi1.5→2 的该项反增 0.24；GSM8K 另有局部 accuracy 退步。其旧/新 teacher 的可用性与对齐成本并非所有上线环境具备。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已有「新答对不能抵销旧对新错」、同请求配对和全请求分母；不把本次 compatibility adapter 写成放行保证。

### [Human-like Episodic Memory for Infinite Context LLMs](https://arxiv.org/html/2407.09450v1)

§3.1–4 使用 next-token surprise 和 K 相关性修正在线分段，以段而非固定 token 块为索引单位，匹配的相关段与邻接 recall 分开；待检索的 evicted KV 仍得保存。这改变的是长历史选择粒度，不是 Agent 生命周期或有界记忆。§4.1 Tbl.1 在与 InfLLM 对齐的 4K+2K 设置比较，LongBench 最佳总体平均增加 1.8 点（相对 4.3%），并非每项、每种组合都更好；单任务最大值和整体方案不能合并。Tbl.2 在 PG-19 上另给 Mistral-7B/LLaMA2-7B 分段图指标，并非这项问答质量的独立模型复现。原版未建立全历史驻留预算、长期时延/SLO 或无限长度保证。

### [Weight Block Sparsity: Training, Compilation, and AI Engine Accelerators](https://arxiv.org/html/2407.09453v1)

§IV–VII 控制张量块、编译器压紧数据、生成 AIE2 运算分配；在 ResNet-50/Inception V3/VGG16 的权重稀疏 fine-tune 与执行时间估计中，张量不能均分会生成失败，VGG16 8×8 的配置也可比 7×7 更慢。小样本准确率、静态通道布局、AIE2 估时和真实设备吞吐不能串成同一比值。项目只采用「零比例不能直接推出跳算与延迟」的硬件协同证据，不把它写成 LLM block sparsity 基准。

### [Instruction Tuning for Secure Code Generation](https://arxiv.org/html/2402.09497v2#S6.SS2)

v2 新增 §6.2/Tbl.4 未进入训练集的缺陷类别、Fig.4 的五种子过采样对照及 Tbl.5 的需求语义切片。防守读法是把已见类型收益、未见类型泛化和一般功能分别验收；未见类不能从已见安全分外推，相同测试集上的修复率也不证明代码无漏洞。仅考虑防守的评价边界，不记录漏洞构造、样例或复现过程。

### [Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models](https://arxiv.org/html/2402.19449v2)

v1 已有 GPT2-Small/WikiText-103 的词频分组和合成/小型视觉对照；v2 §2/Fig.3、App.B Figs.11–13 增加 ResNet18/ViT 的 ImageNet 均匀与重尾子采样比较，ResNet 的均匀子集按近似同样本数对照重尾子集。后者扩大 Adam/SGD 的低频类 loss 差，说明不是「只看训练语言即可预知」；数据增强、超参、分组训练损失和最终泛化仍不同，不能认定重尾是唯一原因或给任意网络学习率处方。

### [Bifurcated Attention: Accelerating Massively Parallel Decoding with Shared Prefixes in LLMs](https://arxiv.org/html/2403.08845v2#S5.SS3)

共享 prefix KV 与各自 suffix 原分路在 v1 已有；v2 §5.3/Tbl.1 新加同 GPT-Fast 7B/32 层/32 heads 的 Torch SDPA/拆分路径、是否 compile 的对照。8K 前缀下，compiled batch 16 时分路更低，batch 2 则反向；32K 还出现小 batch 反侧及 OOM。与旧 DeepSpeed 推理设置分开，不把其设备和精度移给这张表。同前缀批量采样的 per-token 对照不是任意 prompt、服务 TTFT、动态流量或截断后的等价证明。

### [vAttention: Dynamic Memory Management for Serving LLMs without PagedAttention](https://arxiv.org/html/2405.04437v2#S6.SS3)

v1 已有连续虚拟地址加动态页映射；v2 §6/Figs.8,11–12 新增静态 50 请求 makespan 及页粒度两类约束。vLLM 0.2.7 同框架换 FlashAttention/FlashInfer paged 与非 paged 底座，对 Yi-6B（单 A100 80GB）、Llama-3-8B/Yi-34B（两张 A100 80GB、TP=2）扫 32K～128K、prefill:decode 500/100/50；更偏 prefill 时受益一般更大，某些 decode 对照持平或底座顺序翻转。分离虚拟映射与 kernel/粒度收益，静态 trace 不是随机请求排队、同 SLO QPS 或所有设备上的分页结论。

### [Improving Alignment and Robustness with Circuit Breakers](https://arxiv.org/html/2406.04313v4)

v4 相对 v3 新列 Tbl.5 通用能力分项、更新 Tbl.2 探针/干预防守比较及覆盖描述；保留未拒绝率、干净有用性和单评价切片不能互代。原模型、特定测试集和 classifier/人工核验的口径仍限制安全结论，不把表格的防守读数扩成现行部署承诺；未采用具体绕过、样例或配置。

### [On scalable oversight with weak LLMs judging strong LLMs](https://arxiv.org/html/2407.04622v2)

v2 修订 Fig.3 并新增 App. Fig.A.9 的 open 与 assigned-role consultancy 对照。由参与者选哪侧辩护，与外部固定角色会改变「正在辩护正确答案」的题目集合；开放条件在错答切片较差不等于角色环境对同题的因果效应。区间和有限阅读问题、inference-only 模型角色没有证明优化后的均衡或安全。

## 5. 缺口与下一步

- 本窗终态保留项：META/FAIR、DeepSeek、Kimi、智谱、Seed 技术 Blog、百度及 MiniMax 只恢复 §2 的有限入口。需要能指明 7 月 15 日北京窗口的官方目录快照或带日期作者原文，才定点重开相应行；既不进入 Books 或作为正面证据，也不从现存上/下界推定无遗漏。用户暂停的 Hunyuan 及不可拆分链路、指定 OpenReview 条目与 AI for Science 不重开，不用于覆盖或正面证据。
- 本窗终态保留项：[SmolLM-135M](https://huggingface.co/HuggingFaceTB/SmolLM-135M) 的仓库创建、权重提交可落本窗，但不能独立证明当时对公众开放。只有同期公开可见的原件、可信历史快照或作者明确回指才重开 artifact 日期；本窗不计该事件，不用于候选、Books 或完整性断言。

窗外线索（不阻塞本窗）：[SmolLM 技术稿原 PR](https://github.com/huggingface/blog/pull/2217) 于 `2024-07-16T15:23:01Z` 公开，属北京时间 7 月 16 日，原稿已有技术机制；和上面不明的权重公开事件不是同一证据。不得回填到本窗。

## 6. 复核

复核者：主审（非 `jul16` 报告与 Ch34 新段作者）

结论：通过

核对 14 个日源、注册主题的原榜停止位和 30 个家族的入窗、证据、审阅层级与 Books 处置；24 个 `New`、6 个 `Replacement` 均在原榜定位，证据段与候选一对一。按来源/主题抽检范围外、论文/制品日期、既有方法复发；定点核 H2O-Danube3、SmolLM 和重要修订的实际新结论。验证 COCOM 的基线/压缩率与型号同时报告，Bifurcated Attention 收窄为同 GPT-Fast 测试的反侧，不把另一执行路径的设备配置附进来。Ch34 核原 v1 Theorem 3、实际写入与过渡；确认原闭式解保留，Ch27 和 Ch66 的既有原则不重写。5～6 分只在实际安全边界或重要修订上加深，不做全榜复读。

V3、相对链接和 diff 空白检查通过；未暂存、提交或推送。
