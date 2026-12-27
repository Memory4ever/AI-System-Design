# Daily Research — 2023-04-13

**规范：** V3
**窗口：** 2023-04-12 ～ 2023-04-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:15:53+08:00

## 1. 结论

已恢复 04-12 实际公告，非作者复核通过 16 个 arXiv 确版与 Dolly、DeepSpeed 两条具名发布。值得保留：固定到达率重测测试时适配，把 PEFT 参数与可跳过的执行分账，分技能测生成并校准代理。DeepSpeed-Chat 补的是当窗作者技术公告，不是下一窗 tag 的实现。本次无 Books 实际改动。

## 2. 来源覆盖

精确日切片与 CDX 范围见[当日发现记录](../_sources/daily-20230413/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)当前 1,492 项按北京时间当窗 0；Research 精确 URL 的 CDX 同窗无抓取。 | 受阻 | News 非同期 Research 全目录。 |
| SRC-ANTHROPIC | [Research 同窗快照](../_sources/daily-20230413/anthropic-research.20230412150709.html.gz)实读 04-12 15:07:09Z 的可见日期列表，最新为 2023-03-16 Privileged Bases，页头 RLHF 是 2022-04-12；本窗可见条目无命中。 | 已检查 | 只核 Research 快照可见目录；News 固定 URL 同窗 CDX 空，未恢复该入口同期覆盖。 |
| SRC-GOOGLE-AI | [Research Blog Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-11T16:00:00Z&published-max=2023-04-12T16:00:00Z&max-results=50) 1 条，医疗应用只按题名、栏目及时间排除；Publications 与 DeepMind 两入口同窗 CDX 空。 | 受阻 | 博客切片不能代同期论文与 DeepMind。 |
| SRC-META-AI | 新旧 Research 固定入口同窗 CDX 空。 | 受阻 | 缺有日期的同期目录或具名正文。 |
| SRC-QWEN | 官方站同窗 CDX 空；[通义发布公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明确口径是北京 04-11，窗外。 | 受阻 | 此公告不是 04-12 技术目录。 |
| SRC-DEEPSEEK | 官方首页同窗精确 CDX 200 空，未获当日具名官源。 | 受阻 | 缺同期注册模型线可检索入口。 |
| SRC-MOONSHOT | 定点查官方博客 URL 同窗 CDX 200 空，未获当日具名官源。 | 受阻 | 缺同期模型线可检索入口。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问原入口及镜像。 | 受阻 | 仅明确解除暂停后重开。 |
| SRC-ZAI | Research 同窗 CDX 空；[官方 PR #526](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/526)合并 04-12 14:49:54Z，只改社区项目列表；提交索引及具名补丁另见 [sidecar](../_sources/daily-20230413/DISCOVERY.md#具名恢复和修订)。 | 受阻 | 代码窗口仅以 PR 字段证该 merge；其他提交戳不证公开时刻。缺同期 Research 目录。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按 `x-tt-locale` US/CN × 论文/博客为 11/0/0/0，均无下一页；`PublishDate` 换北京时间，本窗 0，邻界 02-20、05-25。 | 已检查 | 仅覆盖现行可筛年档，不代表历史全集。 |
| SRC-BAIDU-ERNIE | 文心博客 URL 同窗 CDX 200 空，develop 当窗索引复查 403 限流。 | 受阻 | 缺同期技术目录，不能据未知分支证明无具名版本。 |
| SRC-XIAOMI-MIMO | [公司原始披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将首个开源 MiMo 推理模型定在 2025-04。 | 不适用 | 只指注册的 MiMo 线。 |
| SRC-MINIMAX | 两语种博客 URL 同窗 CDX 空，英文精确入口已独立复跑。 | 受阻 | 缺可按日核的同期官方模型正文。 |
| SRC-ARXIV | [实际榜单](../_sources/daily-20230413/20230412.arxiv.20230412011128.html.gz) Wed, 12 Apr 23；New 304 / Cross 37 / Replace 190。完成[有界主题、五项具名临界及六组版本比对](../_sources/daily-20230413/DISCOVERY.md)。 | 已检查 | 不把 531 个榜位作精读数量，不声称所有学科或站外覆盖。 |
| SRC-DEEPSPEED | 仅因具名发布触发：[公开 PR #3185](https://api.github.com/repos/deepspeedai/DeepSpeed/pulls/3185)于 04-11 17:22:43Z 合并、[确版作者公告](https://github.com/deepspeedai/DeepSpeed/blob/f09448c2558f2dccf81d67b13d4e0aa8c1a9568e/blogs/deepspeed-chat/README.md)当窗可证。 | 已检查 | 只核此具名博客，不覆盖周档；tag 是下一窗事件。 |
| 表外：[Databricks](https://www.databricks.com/blog/2023/04/12/dolly-first-open-commercially-viable-instruction-tuned-llm) | 作者公告结构化出版时间 04-12 06:15Z，正文显示美西 04-11；已核数据、模型和代码各自入口。 | 已检查 | 只核具名发布，不覆盖机构目录或证明各制品同时首可见。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TACOS: Topology-Aware Collective Algorithm Synthesizer for Distributed Training](https://arxiv.org/pdf/2304.05301v1) | 2023-04-12 | 依链路图和时间占用合成 collective 执行；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [RRHF: Rank Responses to Align Language Models with Human Feedback without tears](https://arxiv.org/pdf/2304.05302v1) | 2023-04-12 | 对已有候选同时约束响应概率排序和最优示范拟合；2+2+2=6 | 标准完成 | 仅报告：采样池及 reward 条件不支持等价替代 PPO |
| [Teaching Large Language Models to Self-Debug](https://arxiv.org/pdf/2304.05128v1) | 2023-04-12 | 把普通生成代码的测试、解释和执行差额转成局部修改依据；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md#reflection-应输出可执行诊断) |
| [Revisiting Test Time Adaptation under Online Evaluation](https://arxiv.org/pdf/2304.04795v1) | 2023-04-12 | 固定到达率，测更新耗时改变数据可见性导致的排序翻转；2+2+2=6 | 标准完成 | 仅报告：基准硬件、到达率与错过策略不能当通用调度 |
| [Binary Latent Diffusion](https://arxiv.org/pdf/2304.04820v1) | 2023-04-12 | 编码状态由 VQ/实数改为 bit 表示和对应 Bernoulli 扩散；2+2+2=6 | 标准完成 | 仅报告：二值重构、生成和墙钟不能互换 |
| [Conditional Adapters: Parameter-efficient Transfer Learning with Fast Inference](https://arxiv.org/pdf/2304.04947v1) | 2023-04-12 | 让 token 门直接约束重路径执行，不只限制增参；2+2+2=6 | 标准完成 | 仅报告：全 K/V 和稀疏 K/V 的证据分别保留 |
| [Improving Vision-and-Language Navigation by Generating Future-View Image Semantics](https://arxiv.org/pdf/2304.04907v1) | 2023-04-12 | 用实际未来视角导出策略预训练目标；2+1+2=5 | 标准完成 | 仅报告：模拟图与离散语义结果不能批准现实世界模型 |
| [Improving Image Recognition by Retrieving from Web-Scale Image-Text Data](https://arxiv.org/pdf/2304.05173v1) | 2023-04-12 | 从外部图文库读向量并有权融合，替代分类头独自覆盖长尾的假设；2+2+2=6 | 标准完成 | 仅报告：受限 backbone、分类任务和外库 |
| [HRS-Bench: Holistic, Reliable and Scalable Benchmark for Text-to-Image Models](https://arxiv.org/html/2304.05390v1) | 2023-04-12 | 以技能分层的构造和人工抽核审计自动对齐分数；2+1+2=5 | 标准完成 | 仅报告：模块人机相关不代表整套评估无偏 |
| [Pinpointing Why Object Recognition Performance Degrades Across Income Levels and Geographies](https://arxiv.org/html/2304.05391v1) | 2023-04-12 | 用纹理等可观察因子和有界干预诊断群体退化；2+1+2=5 | 标准完成 | 仅报告：图像切片不足以识别地理或收入的因果效应 |
| [Free Dolly: Introducing the World's First Truly Open Instruction-Tuned LLM](https://www.databricks.com/blog/2023/04/12/dolly-first-open-commercially-viable-instruction-tuned-llm) | 2023-04-12 | 人工重做指令数据，分开发布数据、代码、权重；2+1+2=5 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#data-lineage-是训练可复现性的前提) |
| [Generative Knowledge Selection for Knowledge-Grounded Dialogues](https://arxiv.org/html/2304.04836v1) | 2023-04-12 | 从逐片分类改为封闭候选的标识生成并链接历史对话；2+1+2=5 | 标准完成 | 仅报告：小规模候选集不替代开放库 |
| [Life Regression based Patch Slimming for Vision Transformers](https://arxiv.org/html/2304.04926v1) | 2023-04-12 | 一次预测 patch 寿命而非逐层重作决策；2+2+2=6 | 标准完成 | 仅报告：分类吞吐不推 MLLM 输入保真 |
| [Re-imagine the Negative Prompt Algorithm: Transform 2D Diffusion into 3D, alleviate Janus problem and Beyond](https://arxiv.org/html/2304.04968v1) | 2023-04-12 | 去除负条件沿正向的去噪分量；2+1+2=5 | 标准完成 | 仅报告：方向几何近似不代表真实语义独立 |
| [Approximating Human Evaluation of Social Chatbots with Prompting](https://arxiv.org/html/2304.05253v1) | 2023-04-12 | 同一 LLM 生成交互再评分，分层与人评对照；2+1+2=5 | 标准完成 | 仅报告：有限相关不能免采样器或 judge 偏差审计 |
| [Sim-T: Simplify the Transformer Network by Multiplexing Technique for Speech Recognition](https://arxiv.org/html/2304.04991v1) | 2023-04-12 | 参数共享以外还复用 attention 分数，后者改变 QK 执行；2+1+2=5 | 标准完成 | 仅报告：声学实验不保证通用注意力复用或净速 |
| [Language Control Diffusion: Efficiently Scaling through Space, Time, and Tasks](https://arxiv.org/html/2210.15629v2) | 2023-04-12 | v1→v2 重要修订：高层扩散产生长程低维计划，独立低层策略执行；不重复评分 | 深入完成 | 仅报告：模拟长程对照与更慢逐动作墙钟并存，证据不足以新增物理执行规则 |
| [DeepSpeed Chat: Easy, Fast and Affordable RLHF Training of ChatGPT-like Models at All Scales](https://github.com/deepspeedai/DeepSpeed/blob/f09448c2558f2dccf81d67b13d4e0aa8c1a9568e/blogs/deepspeed-chat/README.md) | 2023-04-12 | 具名技术公告把 RLHF 第三阶段分为同 actor 的生成/更新两条执行路径；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的阶段布局与可核成本 |

## 4. 证据与知识整合

### [TACOS: Topology-Aware Collective Algorithm Synthesizer for Distributed Training](https://arxiv.org/pdf/2304.05301v1)

v1 §§IV–VIII / Figs. 18–21：按拓扑和链路占用为消息块分配时隙，可用 ILP 或贪心合成归约路径。Fig. 18 真实 NCCL 2.4.6 Ring 只校准模拟器，平均误差 5.21%；Fig. 19 的 25 节点 Mesh、20 节点 DragonFly 不是新方案上机测量。保 topology、消息大小、并发和合成费；Ch36 已有时间展开、资源范围及模拟与实测分责。

### [RRHF: Rank Responses to Align Language Models with Human Feedback without tears](https://arxiv.org/pdf/2304.05302v1)

v1 §3.1–3.2 / §4.2 Tables 2、4：对已采候选按外部分数排序，最优样本另做 SFT。Alpaca 设置自动 reward PPO -1.03、RRHF DP -1.02；人评 RRHF 对 PPO 为 28 胜、52 平、20 负。候选池、代理标签和在线探索不统一，采样、评分仍付费，不证明因果优于或等价 PPO。

### [Teaching Large Language Models to Self-Debug](https://arxiv.org/pdf/2304.05128v1)

v1 §§3、5 / Tables 1–3：在普通代码生成任务用执行结果、解释或测试复用先前候选，设迭代上限。Spider Codex 81.3，简单反馈 81.3，加解释 84.1；MBPP 单样本 61.4，加测试和解释 69.8，另有多样本对照。每轮调用、执行和测试都付费；普通编程成功不签发测试外可靠性。Ch80 已保留验证转诊断与有界修复。

### [Revisiting Test Time Adaptation under Online Evaluation](https://arxiv.org/pdf/2304.04795v1)

v1 §§3–5 / Table 2：固定到达流，用适配相对前向的计算成本决定何时才可再更新，对全部输入计分。ImageNet-C episodic 中 TENT/SHOT 离线错误率 57.3/59.9，在线 61.6/59.1，排序反转；不是所有方法都退化。实际采用时需固定到达率、适配可见人口、预测策略和硬件。

### [Binary Latent Diffusion](https://arxiv.org/pdf/2304.04820v1)

v1 §§3–5 / Tables 4–5：二值编码用直通估计，前向 Bernoulli 扰动和相应反向预测不能复用 VQ ID 语言。LSUN Bedroom 16² 二值 SSIM 0.75，高于实值 0.70 和 VQ 0.62，而 PSNR 24.02 低于实值 24.08；Churches 64 步 binary FID 4.36，256 步 absorbing 5.44，非同预算或墙钟。编码、训练及解码仍在费用内。

### [Conditional Adapters: Parameter-efficient Transfer Learning with Fast Inference](https://arxiv.org/pdf/2304.04947v1)

v1 §§2–4 / Tables 1–3：先取 top-k token，未选者不走相同重路径；k-to-all 仍读全部 K/V，k-to-k 不读。T5 三任务三规模同 parallel adapter 对照，r=3 平均差 +0.2/-0.3，r=5 为 -0.6/-2.1。吞吐取决于形状、聚散和执行实现，不用可训练参数量替代墙钟。

### [Improving Vision-and-Language Navigation by Generating Future-View Image Semantics](https://arxiv.org/pdf/2304.04907v1)

v1 §§3–4 / Table 2：实际未来视角经图像编码和码本转成预训练标签，和动作预测共同训练。R2R 未见验证中三辅助任务全关 SR/SPL 64.4/58.8，联合 68.1/62.3，单一 APIG 66.3/60.9。预训练数据和码本需付费；测模拟策略，不是推理端渲染新视角或现实安全。

### [Improving Image Recognition by Retrieving from Web-Scale Image-Text Data](https://arxiv.org/pdf/2304.05173v1)

v1 §§3–4 / Fig. 3、Table 1：冻结 ViT 查询共享外部图文库，注意力融合近邻 value。ImageNet-LT 少样本 MLP 66.9、均值 k-NN 75.7、所提方法 74.5，整体 75.2/75.8/78.3。外库曝光、噪声、存储及在线 I/O 未证明净省。

### [HRS-Bench: Holistic, Reliable and Scalable Benchmark for Text-to-Image Models](https://arxiv.org/html/2304.05390v1)

v1 §§3–5 / §5.5：拆开计数、布局、文字、情感等技能，以 AMT 抽核约 10% 数据。模块级 UniDet F1 人机 Pearson 作者报 0.93，文字检测/识别 0.98/0.96；与整图端到端评分不是同一证据。代理漏检、标签和额外人评都须分账。

### [Pinpointing Why Object Recognition Performance Degrades Across Income Levels and Geographies](https://arxiv.org/html/2304.05391v1)

v1 §§2–6 / Tables 1–3：给特定对象图像标因素，辨别性能差不能直接归地理。Table 3 纹理切片 ResNet-50 至去偏变体的 top-5：整体 32.2→33.0、低收入 25.2→29.3、非洲 18.6→21.6、亚洲 24.4→25.0。有限原始分布与训练变体不证明人口因果；需重做支持和标签审计。

### [Free Dolly: Introducing the World's First Truly Open Instruction-Tuned LLM](https://www.databricks.com/blog/2023/04/12/dolly-first-open-commercially-viable-instruction-tuned-llm)

[公告](https://www.databricks.com/blog/2023/04/12/dolly-first-open-commercially-viable-instruction-tuned-llm)、[数据卡](https://huggingface.co/datasets/databricks/databricks-dolly-15k)、[模型卡](https://huggingface.co/databricks/dolly-v2-12b)分别记录约 15k 人工指令、Pythia 底模和制品条款。数据卡标 CC BY-SA 3.0，模型仓另列 MIT；仅记原作者字段，不作法律意见。不拿基础模型/数据一起变化证明同模型收益。Ch27 已要求分版本 provenance、许可及用途。

### [Generative Knowledge Selection for Knowledge-Grounded Dialogues](https://arxiv.org/html/2304.04836v1)

v1 §§3–5 / Tables 1、4：用序列模型同时读封闭候选与带链接的历史并生成局部片段 ID。WoW unseen 完整 KF1 28.1，输入上限三片段 20.9，选两个也未提高（27.6）。候选、标识、上下文和解码都有成本。[ACL Anthology](https://aclanthology.org/2023.findings-eacl.155/)标正式发表 2023-05，晚于本窗实榜，未发现该会议页支持早发。

### [Life Regression based Patch Slimming for Vision Transformers](https://arxiv.org/html/2304.04926v1)

v1 §§III–IV / Tables I、III：一次估计 patch 后续存活层，提前退出与逐层复算是不同执行边界。DeiT-S 从 79.8 top-1、503.9 img/s 到 79.3、704.8；同表 DeiT-B 262.0 反低于 Evo-ViT 273.1。提前锁定失去后续纠错，仍有额外训练和数据移动。

### [Re-imagine the Negative Prompt Algorithm: Transform 2D Diffusion into 3D, alleviate Janus problem and Beyond](https://arxiv.org/html/2304.04968v1)

v1 §§2、4 / Fig. 2、Table 1：负向约束与主体重叠时，用本时刻正向分量的正交余项，改变每步去噪控制。受限视角 side/back 成功率原 SD 42.0/14.6、原负基线 12.7/2.0、Perp-Neg 73.1/40.4。背面多数仍失败，额外条件有费用，正交不等真实语义独立或 3D 正确。

### [Approximating Human Evaluation of Social Chatbots with Prompting](https://arxiv.org/html/2304.05253v1)

v1 §§3–5 / Table 1：先和 bot 生成参与者轨迹再用 LLM 打分。有限 iEval 系统级相关：zero-shot 带说明 0.651、无说明 0.748，few-shot 带说明 0.954。各 prompt 的标注视角与样本范围均影响排序；不能把同一模型角色共享变成偏差已消除，仍需独立人评与成本比较。

### [Sim-T: Simplify the Transformer Network by Multiplexing Technique for Speech Recognition](https://arxiv.org/html/2304.04991v1)

v1 §§III–IV / Table VI：组首层生成 softmax 注意力，下游层共享该矩阵但读取各自变换的值；分数重用的执行差额不等参数共享。Aishell-1 对照 30.36M 参数/5.6% CER、同时复用两端 9.32M/5.6%；表中并非只改分数一项，不签发 LLM 的 KV 缓存、延迟或通用质量。

### [Language Control Diffusion: Efficiently Scaling through Space, Time, and Tasks](https://arxiv.org/html/2210.15629v2)

本日 Replace，[v1 LAD](https://arxiv.org/html/2210.15629v1) §2–3 只有语言条件扩散及五任务短程对比（平均 0.72，HULC 0.76）；v2 §§3.1–3.4 在所用 HULC 低层目标编码器的 32 维空间生成计划，按设定频率重新规划，中间交目标条件低层策略执行，既不同于在像素上生成，也不同于在高层直接逐动作输出。§3.2 的近最优结论限低层近似专家、平滑动态等条件及表示层存在性；不授权实际有限预算成功。Table 1 的 34 任务模拟、3 种子×每组 1,000 episodes，HULC-only 与完整 LCD 在 horizon 1 为 82.6/88.7%，horizon 5 为 26.5/32.2%；Table 4 的 Lift Red Block Drawer 91.67→77.00 有反侧。§4.6 Table 5 同低层实现的 MLP 规划器在 horizon 5 达 25.6%，扩散规划 32.2%；仅分解本实现，不证明任何层级规划都需 diffusion。Table 2 的逐动作时间 LCD 0.336 秒，对 Diffuser-1D 1.11、Diffuser-2D 5.02，但对 HULC 0.005 更慢；全版训练 95.3 小时、HULC 82，服务器虽同，作者按不同 GPU 数执行部分基线，不能宣告等资源省费。v1/v2 任务与设置不同，不用 0.72→88.7% 当同协议提升。仅报告这一个层级接口，不把成功或可生成的 latent 当执行许可。

### [DeepSpeed Chat: Easy, Fast and Affordable RLHF Training of ChatGPT-like Models at All Scales](https://github.com/deepspeedai/DeepSpeed/blob/f09448c2558f2dccf81d67b13d4e0aa8c1a9568e/blogs/deepspeed-chat/README.md)

公开 [PR #3185](https://api.github.com/repos/deepspeedai/DeepSpeed/pulls/3185) 的 `merged_at=2023-04-11T17:22:43Z`，北京 04-12 01:22:43；同对象 §4–5/Fig. 2 记录 actor 进入 eval 时用生成/TP/KV 路径，进入 train 时采用训练分片与状态。Figs. 3–5 证据限第 3 阶段作者所列 actor/reward 与单卡或单节点等平台，不把生成子阶段吞吐换成全部 RLHF、同训练质量或实际服务计时。同提交路径下尚未实读到 Hybrid Engine 实现，不能提前写成 tag 已交付；相邻 [04-14 报告](../14/README.md#4-证据与知识整合)才核实 v0.9.0 版代码。Ch36 已覆盖阶段专用布局、重分片费用和 optimizer 权威，不增重复段落。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 各机构未恢复可读同期材料的切片，要有同期可按日核目录或确版作者原件才定点重开。智谱未证其他 Git 对象何时公开，与已核 PR 合并分开；GenKS 如出现可核且早于实榜的正文，只重开该条。混元只在用户解除暂停后定点重开。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[整日独立回执](../_sources/daily-20230413/FINAL_INDEPENDENT.md)复核实际公告和 18 项确版证据、机构恢复与具名排除、Books 处置；确认 Dolly 与 DeepSpeed 深入审阅限各自发布边界，不把后续制品或缺档作为同日证据。
