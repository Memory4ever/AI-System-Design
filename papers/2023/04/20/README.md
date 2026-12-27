# Daily Research — 2023-04-20

**规范：** V3
**窗口：** 2023-04-19 ～ 2023-04-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T12:26:50+08:00

## 1. 结论

4 月 19 日实际 CS 榜为 508 项，未混入早抓到的前一日 882 项。量化和低比特查表说明等价变换、算术与端到端费用不能互代；训练数据方面保显式重复上限和流水实际等待；由模型输出给求解器的方程还需独立检查，求解正确并不等读题正确。16 个候选家族及两处实际书稿写入已通过独立复核；机构同期档缺口仍按 §5 隔离。

## 2. 来源覆盖

[当日发现记录](../_sources/daily-20230420/DISCOVERY.md)列定窗参数、精确 capture 与筛选范围。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 项本窗无；Research 固定 URL 同窗 CDX 空。 | 受阻 | RSS 不代同期 Research 日档。 |
| SRC-ANTHROPIC | [Research 同期快照](../_sources/daily-20230420/anthropic-research.20230419064337.html.gz)实读可见列表，头条 Privileged Bases 为 2023-03-16；页首 RLHF 为 2022-04-12。 | 已检查 | 只核 Research 可见页；News 同窗 CDX 空，未恢复该分支。 |
| SRC-GOOGLE-AI | [精确 Blogger Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-18T16:00:00Z&published-max=2023-04-19T16:00:00Z&max-results=50)一项热图博客，按更早 DOI 去重。Google Publications CDX 200 空；[DeepMind Publications 同窗原件](../_sources/daily-20230420/20230418171226.deepmind-publications.html.gz)首屏 12 个早 arXiv ID、有 Next；DeepMind Blog 超时。 | 受阻 | 可见博客、论文首屏均不代表两机构同期日档。 |
| SRC-META-AI | [旧 Publications 实页](../_sources/daily-20230420/meta-publications.20230419081907.html.gz)首屏为 6 月 18–22 日期的卡片，仍需 Load More；现行 Research URL 无同窗抓取。 | 受阻 | 标称活动日期不能当首公开，首屏不证明日覆盖。 |
| SRC-QWEN | 官方主页同窗 CDX 空；[具名通义原公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明标北京 04-11，窗外。 | 受阻 | 仅排除这条早发，缺同窗具名技术原件或目录。 |
| SRC-DEEPSEEK | 当前顶层精确同窗 CDX 空。 | 受阻 | 缺同期可检索档。 |
| SRC-MOONSHOT | Kimi 博客同窗 CDX 空。 | 受阻 | 缺同期注册模型线原件。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问。 | 受阻 | 只在用户解除后定点重开。 |
| SRC-ZAI | Research 同窗精确 CDX 空；[ChatGLM 主支日期索引](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-18T16%3A00%3A00Z&until=2023-04-19T15%3A59%3A59Z&per_page=100)实有 7 项，具名 [PR #707](https://github.com/zai-org/ChatGLM-6B/pull/707)公开并合入。 | 受阻 | 本次只核具名交付与相邻排除；日期索引非机构研究完整目录。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)US/CN 论文/博客为 11/0/0/0、无续页，`PublishDate` 换为北京时间本窗 0。 | 已检查 | 只限当前按年档案，不代完整历史档。 |
| SRC-BAIDU-ERNIE | 文心博客同窗精确 CDX 200 空；[develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-18T16%3A00%3A00Z&until=2023-04-19T15%3A59%3A59Z&per_page=100)日期切片 200 空。 | 受阻 | 缺同期技术目录、公开事件或具名文章，非已证机构零发布。 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首开源 MiMo 推理模型为 2025-04。 | 不适用 | 只对注册 MiMo 模型线。 |
| SRC-MINIMAX | 英文博客同窗 CDX 重试 200 空；中文 TLS 错未恢复。 | 受阻 | 缺同期具日可核目录或原文。 |
| SRC-ARXIV | [实榜](../_sources/daily-20230420/20230419.arxiv.20230419003105.html.gz) Wed 19 Apr，264 New / 30 Cross / 214 Replace；登记侧 681 DOI/3 页仅作线索；见[实查主题与版本](../_sources/daily-20230420/DISCOVERY.md)。 | 已检查 | 受主题与安全边界约束，不称全学科逐篇或无遗漏。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Outlier Suppression+: Accurate quantization of large language models by equivalent and optimal shifting and scaling](https://arxiv.org/html/2304.09145v1) | 2023-04-19 | 先解决激活不对称离群，再重分量化负担；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 分布诊断](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)，已写并通过[独立 POST](../_sources/daily-20230420/FINAL_INDEPENDENT.md) |
| [UniMax: Fairer and more Effective Language Sampling for Large-Scale Multilingual Pretraining](https://arxiv.org/html/2304.09151v1) | 2023-04-19 | 以语言重复次数上限决定预算再分配，而非单调增加尾部重采样；2+2+2=6 | 标准完成 | 仅报告：语言和规模有反侧，不宣称普遍公平 |
| [DeepGEMM: Accelerated Ultra Low-Precision Inference on CPU Architectures using Lookup Tables](https://arxiv.org/html/2304.09049v1) | 2023-04-19 | CPU 对 subbyte 算术换查表、位拼装和 SIMD shuffle；2+2+2=6 | 标准完成 | 仅报告：本 2023 CPU 工作与当代同名 GPU 库无关 |
| [Understand Data Preprocessing for Effective End-to-End Training of Deep Neural Networks](https://arxiv.org/html/2304.08925v1) | 2023-04-19 | 通过流水分解实证预处理搬到 GPU 后的资源竞争；2+2+2=6 | 标准完成 | 仅报告：DALI 与 CPU/IO 组合是否净省取决于训练消费者 |
| [Align your Latents: High-Resolution Video Synthesis with Latent Diffusion Models](https://arxiv.org/html/2304.08818v1) | 2023-04-19 | 对画面预训 latent diffusion 补时间层，上采样也保持时序责任；2+2+2=6 | 标准完成 | 仅报告：逐帧美感与序列一致性要分验 |
| [SViTT : Temporal Learning of Sparse Video-Text Transformers](https://arxiv.org/html/2304.08809v1) | 2023-04-19 | 同时控制 attention 边和视觉 token 节点，随 clip 长度调整稀疏训练；2+2+2=6 | 标准完成 | 仅报告：特定视频检索设定，不给统一稀疏或内核规则 |
| [Behavior Retrieval: Few-Shot Imitation Learning by Querying Unlabeled Datasets](https://arxiv.org/html/2304.08742v1) | 2023-04-19 | 少量目标轨迹先作为相关性查询，避免把次优轨迹无差别并入；2+2+2=6 | 标准完成 | 仅报告：嵌入距离是代理，不确认真实闭环安全 |
| [On Uncertainty Calibration and Selective Generation in Probabilistic Neural Summarization: A Benchmark Study](https://arxiv.org/html/2304.08653v1) | 2023-04-19 | 区分序列/词概率校准与按 coverage 拒绝低质量输出；2+1+2=5 | 标准完成 | 仅报告：文本重合代理和不同预算不能定义通用置信 |
| [Romanization-based Large-scale Adaptation of Multilingual Language Models](https://arxiv.org/html/2304.08865v1) | 2023-04-19 | 罗马化减少未见文字的词表压力，但须和扩表初始化对照；2+1+2=5 | 标准完成 | 仅报告：正字法/任务迁移风险不能只看 token 数 |
| [Solving Math Word Problems by Combining Language Models With Symbolic Solvers](https://arxiv.org/html/2304.09102v1) | 2023-04-19 | 普通代数任务把文本形式化与求解器求解拆分；2+2+2=6 | 标准完成 | 仅报告：外部精确求解不能替代题干语义验收 |
| [NaturalSpeech 2: Latent Diffusion Models are Natural and Zero-Shot Speech and Singing Synthesizers](https://arxiv.org/html/2304.09116v1) | 2023-04-19 | 文本证据：语音 codec 产连续向量供扩散，时长/音高条件另算；2+2+2=6 | 标准完成 | 仅报告：只记录语音技术数据，不审或使用任何音频或音乐 |
| [Perspectives on Large Language Models for Relevance Judgment](https://arxiv.org/html/2304.09161v1) | 2023-04-19 | 人机相关性标注在同一 query/passage 对上的一致率直接对照；2+1+2=5 | 标准完成 | 仅报告：有限评审、闭源模型和分级任务不支撑替换标注员 |
| [Grounding Classical Task Planners via Vision-Language Models](https://arxiv.org/html/2304.08587v1) | 2023-04-19 | 分开动作前置条件和执行后的状态核对，对 VLM 提问具状态语义而非只问动作名；2+2+2=6 | 标准完成 | 仅报告：普通家务代理、模拟和小型部署不构成真实安全认证 |
| [Fast and Straggler-Tolerant Distributed SGD with Reduced Computation Load](https://arxiv.org/html/2304.08589v1) | 2023-04-19 | 把接纳完成 worker 数和每 worker 计算份额同时调节，通信占主导时收益降；2+1+2=5 | 标准完成 | 仅报告：凸优化以及时延分布的模型结果，不替现代 GPU 训练对照 |
| [AttMemo: Accelerating Self-Attention with Memoization on Big Memory Systems](https://arxiv.org/html/2301.09262v2) | 2023-04-19 | v1→v2 重要修订：新增稀疏网络组合实验和 LLaMA 相似性上限分责，不重复评分 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 命中口径](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#高命中率首先是统计口径不是端到端加速比例)，已写并通过[独立 POST](../_sources/daily-20230420/FINAL_INDEPENDENT.md) |
| [ptuning-v2微调适配的web_demo.](https://github.com/zai-org/ChatGLM-6B/pull/707) | 2023-04-19 | 已有离线 adapter 恢复路径扩展到项目自带的另一消费者；2+1+2=5 | 深入完成 | 仅报告：入口覆盖有变化，训练、原模型/量化与 adapter 相容规则无新机制 |

## 4. 证据与知识整合

### [Outlier Suppression+: Accurate quantization of large language models by equivalent and optimal shifting and scaling](https://arxiv.org/html/2304.09145v1)

v1 §§3–4 / Tables 3–5：先平移以重新居中偏向一侧的激活通道，再做尺度调节；消费端的线性偏置必须补偿平移，不能只做旋转、缩放或把整数 zero-point 当作同一操作。适用的相邻 LayerNorm/仿射投影可折叠变换并保持理想浮点映射；实际舍入与完整模型回归另验。Table 4 OPT-66B INT6 有/无平移的 PIQA 77.5/76.5、Winogrande 69.4/66.5；BERT INT4 的 MNLI 为平移和缩放 80.2、只缩放 77.7、两者皆无 63.7。保校准集、全部仿射消费者、精度与分组；没有 kernel trace 与端到端实测，不签服务速度。[Ch49 写入回执](../_sources/daily-20230420/BOOKS_SAVE.md)只补非对称中心及偏置补偿，不重复一般等价原则。

### [UniMax: Fairer and more Effective Language Sampling for Large-Scale Multilingual Pretraining](https://arxiv.org/html/2304.09151v1)

v1 §§2–4 / Tables 2–3：按语种语料量设重复上限，先满足有余量的群组再分配不可用预算。Table 2 的 Large TyDi QA，温度 1.0/3.33 为 81.2/82.8，主 UniMax 83.1；重复限制 N=1/5/10 的 82.2/81.5/81.8 是另一组配置，不代主配置。相同模型身份、样本、步数和 tokenizer 是结论条件。Table 3 的 TyDi QA XL，mT5 到 umT5 的 EM/F1 为 78.4/87.6→74.1/85.2，不能由总体平均批准所有语种表现或公平性。

### [DeepGEMM: Accelerated Ultra Low-Precision Inference on CPU Architectures using Lookup Tables](https://arxiv.org/html/2304.09049v1)

v1 §§3–5 / Tables 4–5：把低比特乘积形成 SIMD 可查的表，以重排、lookup 和累加替代不原生支持的标量乘法；尺寸、位宽和表重用影响摊销。i7-9700K/AVX2 上作者 W2/A2 对 QNNPACK INT8，抽取卷积层 geomean 1.66×、所选网络端到端 1.58× 是不同分母；低比特模型经 LSQ 训练，精度和后端并非相同。ARM NEON 无同等正向结果，不是同名 GPU 产品，也不推 LLM 或一般 GEMM 净速。

### [Understand Data Preprocessing for Effective End-to-End Training of Deep Neural Networks](https://arxiv.org/html/2304.08925v1)

v1 §§3–4：Fig. 4 把文件布局、读取、CPU 解码和 GPU augment 放同一时间线；AlexNet 的输入端瓶颈易变为 CPU 限制。Fig. 5b 的 8 GPU ResNet50 是训练端受限，DALI hybrid 用 16 vCPU 足以喂满；预处理搬回 CPU 需 48 vCPU 才喂满、相对报约 3.03% 训练改善。两种模式改变资源用量，初始化、缓存、I/O、GPU 竞争和完整 step 要分计，不能据此批准统一 CPU/GPU 策略。

### [Align your Latents: High-Resolution Video Synthesis with Latent Diffusion Models](https://arxiv.org/html/2304.08818v1)

v1 §§3–4 / Tables 1、3：以图像底座为起点加时序层，视频解码和扩散上采样再看相邻帧。RDS Table 1 左侧同组生成 FVD/FID：LVG 478/53.5、Ours 389/31.6、Ours (cond.) 356/51.9；右侧小模型的 Ours 534.17/48.26 对其 context-guided 508.82/54.16，才是另一组背离例。Table 3 的 image-only→时序解码是重建对照，FVD 390.88→32.94、FID 7.61→9.17；像素上采样是再另一组。图像预训、时序训练和上采样均计费用，不凭帧清晰断言物理运动正确。

### [SViTT : Temporal Learning of Sparse Video-Text Transformers](https://arxiv.org/html/2304.08809v1)

v1 §§3–4 / Tables 1–3：局部/随机/全局边策略控制读域，节点剪裁改变参与token，不互相等价；也可用较短 clip 预训练后逐次扩展。DiDeMo 16 帧直接稀疏训 mean 47.7，4→8→16 为 52.2；帧数、训练课程与比较预算不等，不能用最终 clip 长度作为唯一原因。FLOPs 少也需核稀疏 kernel 是否可用。

### [Behavior Retrieval: Few-Shot Imitation Learning by Querying Unlabeled Datasets](https://arxiv.org/html/2304.08742v1)

v1 §§3–4 / Tables I–III：在状态–动作嵌入里用少量目标演示查相近离线片段，避免简单拼接无关轨迹再 BC。模拟 Office Image 中两种 baseline 0%/10%，retrieval 64%；Office State 是 76%/76%/85%，增幅不统一。真实扰动小样本保真实计数如 3/10 vs 4/10，不能评可靠性；嵌入、库覆盖、检索与策略预算仍需独立。

### [On Uncertainty Calibration and Selective Generation in Probabilistic Neural Summarization: A Benchmark Study](https://arxiv.org/html/2304.08653v1)

v1 §§3–4 / Tables 1–3：把由词概率和序列置信构造的校准指标，与按不确定性拒绝输出的 coverage–risk 分测。DE/SNGP+DE 在 Reddit sequence ECE 0.63/0.90（均乘 10⁻³），全数据平均则 0.88/0.70。十模型集成的采样和显存不同，质量用 ROUGE 等代理，不能把概率排序直接用作跨域事实拒答口径。

### [Romanization-based Large-scale Adaptation of Multilingual Language Models](https://arxiv.org/html/2304.08865v1)

v1 §§3–4 / Tables 2–4：转写把未见书写系统喂给原词表，另比较新 WordPiece 和记忆词汇的初始化。WikiAnn 未见脚本只用原嵌入的均值 18.39→26.89（不转写/转写），另用新词汇/适配方案为 49.01/47.44，应用条件改变结论。转写冲突、文字定位及对原书写的反退需单测，不凭较短 token 审批部署。

### [Solving Math Word Problems by Combining Language Models With Symbolic Solvers](https://arxiv.org/html/2304.09102v1)

v1 §§2–4 / Tables 1–2：在普通代数题中，语言模型输出变量、递增的等式/条件并交 SymPy；语言侧并不凭记忆替代求解器结果，也无法让求解器发现遗漏的自然语言约束。GSM8K 同表 3-shot 声明式+原则+求解器 69.4，声明式但无求解器 22.4；8-shot 原 CoT 62.5 非相同示例预算。检查原题约束、求解失败状态和额外执行成本；不外推其他数学领域。

### [NaturalSpeech 2: Latent Diffusion Models are Natural and Zero-Shot Speech and Singing Synthesizers](https://arxiv.org/html/2304.09116v1)

v1 方法与语音 Table 5：离散 codec 查出的连续嵌入供 latent 扩散生成，时长、音高与文本条件单独注入。仅记录语音表 LibriSpeech/VCTK 中 YourTTS WER 7.10/14.80、所提模型 2.26/6.99；不是同训练数据和预算的隔离实验，也不证明永久话者一致、自然度或可授权使用。未打开演示声音、音乐、歌词或生成任何音频。

### [Perspectives on Large Language Models for Relevance Judgment](https://arxiv.org/html/2304.09161v1)

v1 §§5–6 / Tables 3–5：用同 query/passage 的既有 TREC 人评与 GPT-3.5 分级实作对照，不只列替代观点。Table 5 的 Cohen κ 0.26 是特定二值切分，不能反填 Table 4；κ 0.52 来自所引用的另一人评实验，不是同人口的直接人机并排基准。要按相关级、题型、模型时点、提示和标注费用分开，不能代人工 gold 或批准替换评审员。

### [Grounding Classical Task Planners via Vision-Language Models](https://arxiv.org/html/2304.08587v1)

v1 §§IV–V / Fig. 4、Table II：规划保持权威，VLM 每次分答动作前是否具备状态和动作后是否达成效果；分别重新规划或重新尝试。普通洗碟任务的状态后效视觉检查 0.79、直接问动作是否成功 0.45；跨两种协议的同动作响应不同，不是 VLM 能正确许可执行。作者基线中不查视觉也可胜过低质错误检测，实际机器人仅展示小型操作，不能由代理置信或案例认证可靠性；检查、重试和真实观测都另计。

### [Fast and Straggler-Tolerant Distributed SGD with Reduced Computation Load](https://arxiv.org/html/2304.08589v1)

v1 §§II–IV / Figs. 1–2：按独立随机通信/计算时延优化每步接收数与分配样本数两条轴，保持目标误差回归；实验是 50 worker 的凸设定，停止误差 `1e-3`。计算占主导收益较明显，通信主导时收益趋弱，较有利工况相对 adaptive-k 额外通信约 17%。估计分布、样本偏差、梯度归并及真实 GPU 资源用量均未获生产验证，不能按理论期望替每步尾部和目标质量。

### [AttMemo: Accelerating Self-Attention with Memoization on Big Memory Systems](https://arxiv.org/html/2301.09262v2)

Replace #414。 [v1](https://arxiv.org/html/2301.09262v1) 已有近邻隐藏状态选择 attention probability matrix、映射大内存、按层选用，以及 GPT-2 实验。v2 §6.8/Fig. 14、Table 8 新测与高稀疏模型叠加：保守设置约 19% 加速且准确率 90.31→89.69，激进为 82.97；仍乘当前 V，不作精确前缀/答案缓存。§6.9 的 7B 是两层 APM 相似性，65B 是不同 CPU/GPU 环境计时，不是 65B 启用 memoization 的测量。库的预制、TB 级容量、每层嵌入检索、阈值与概率矩阵实搬，以及误差向后传播须分账；不把相似性或命中代生成质量。

### [ptuning-v2微调适配的web_demo.](https://github.com/zai-org/ChatGLM-6B/pull/707)

[精确 PR 元数据](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/707) `created_at=2023-04-19T13:36:21Z`，`merged_at=14:54:09Z`，`base=main`，北京均为 04-19。[实际 patch](https://github.com/zai-org/ChatGLM-6B/pull/707.patch)新增两个 demo 文件，将本地基座配置和 prefix checkpoint 的装载递交给交互消费者；[主支直接父版 `ptuning/main.py`](https://github.com/zai-org/ChatGLM-6B/blob/1ce0b767b7d66ccdf107ce4f3370e4b86c5d67c9/ptuning/main.py#L107)的评测入口此前已经载入同样的 prefix 参数并用已有量化选项。因此只记可用入口的变化，不记新格式、新量化或性能；没有模型结果、训练安全或任意 checkpoint 兼容的批准证据。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 尚未恢复的机构同期档，仅在有按日期可验的完整列表、具名正文或可核公开事件后定点重开。实读首屏不证明全集；ChatGLM 只记已核 PR 并不推全版本；混元仅用户解除暂停后重开。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）

结论：通过

[整日独立回执及两处实际 POST](../_sources/daily-20230420/FINAL_INDEPENDENT.md)复核 508 项同期原榜、16 个候选家族、具名修订、发布证据和代表排除，核准此前的表项与口径修正，并实读 Ch45、Ch49 的新增段与相邻内容。[Beauvoir 证据回执](../_sources/daily-20230420/SECOND_REVIEW.md)、[Books 独立 PRE](../_sources/daily-20230420/BOOKS_PRE_INDEPENDENT.md)及[写入记录](../_sources/daily-20230420/BOOKS_SAVE.md)保留。
