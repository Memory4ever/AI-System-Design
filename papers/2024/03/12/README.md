# Daily Research — 2024-03-12

**规范：** V3
**窗口：** 2024-03-11 ～ 2024-03-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:55:27+08:00

## 1. 结论

GEAR 展示了不删历史位置、也不一味提高位宽的折中：低比特骨架之外付费保存离群和低秩残差。DeepSeek-VL 保持语言主干所读的视觉序列长度，不意味着高分辨率视觉分支免费；CogView3 的分辨率接力也必须分开报告画质指标、任务和全链费用。Agent 方面，全知剧本的自然度不能代理局部状态下的任务完成，逐步检索亦要把原始文档和自生成中间状态分开。

本次保留 35 个家族（32 个首公开、3 个重要修订；DeepSeek 官方工件与论文在一个家族）。完成 29 项标准审阅、6 项深入审阅。GEAR 已整合并通过非写入者的章内复核；其余为具体论点已覆盖或仅留在日报。未复现实验；外部来源和原件限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 定点补检，结合[官方 RSS](https://openai.com/news/rss.xml) 1,437 条按 `pubDate` 换算北京时间；03-08 治理与 03-13 相邻消息之间无条目 | 已检查 | 只据所见 RSS 切片及具名检索，不保证全站历史无遗漏 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 日期附近官方域，另核 Claude 3 系列 03-04 和 Haiku 03-13 | 受阻 | 查询未见本窗原件；非历史快照 |
| SRC-GOOGLE-AI | [Research](https://research.google/blog/) / [DeepMind](https://deepmind.google/research/) 定界当日博客与论文：Chain-of-Table 是转述、Gemini 1.5 Pro 有窗外官方材料；Verily/Google 多语论文归 arXiv | 已检查 | 按日期与主题入口，不声明全站存档完整 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 日期附近查官方研究论文、生成与训练技术稿；03-14 PerCo 页面不算 03-11 | 受阻 | 现代公共目录不能证明本窗零 |
| SRC-QWEN | [官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 定界 02-04 Qwen1.5 / 03-28 MoE，补中文和同日变体，无本窗发布 | 已检查 | 无；只及所查官方博客主题切片 |
| SRC-DEEPSEEK | [作者仓](https://github.com/deepseek-ai/DeepSeek-VL) DeepSeek-VL 03-11 工件配 arXiv New 公告 | 已检查 | 不以工件对象创建时间认作首次公开 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog) 可见至 05-29，补组织仓与双语精确日/长上下文 | 受阻 | 当时目录没有覆盖到指定日，无具名同日材料 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，不查询 | 受阻 | 用户暂停；不据此称零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查、双语日期/GLM、组织仓定位 CogView3，与主榜合并 | 受阻 | 可恢复现代页面，不证明早期列表完备 |
| SRC-BYTEDANCE-SEED | [2024 官方目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 实际读论文 47 条（0/20/40，60 无尾项）、博客 2 条（0/20）并按北京时间筛；ID 220 的原件属 2025 | 受阻 | 公开列表 47 对外层 52，博客 2 对 31；没有补造零命中 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/) / [ERNIE](https://github.com/PaddlePaddle/ERNIE) 用日期变体和训练/推理/视觉名称 | 受阻 | 现目录/仓记录未能恢复本窗整份技术发布目录 |
| SRC-XIAOMI-MIMO | [MiMo 模型族官方仓](https://github.com/XiaomiMiMo/MiMo) 首系列晚于 2024-03-11 | 不适用 | 无 |
| SRC-MINIMAX | [研究博客](https://www.minimax.io/blog)、中文博客、仓及 Agent Tech Blog 日期/abab 定点 | 受阻 | 未恢复当时技术目录，未发现本窗具名原件 |
| SRC-ARXIV | [03-11 官方历史快照](https://web.archive.org/web/20240311041739id_/https://arxiv.org/list/cs/new) New 368、Cross 36、Replacement 232 到各段末，十二指定分类按主题缩窄；凭当前 Abs 核有效版本 | 已检查 | 不将宽榜条数、提交日或题摘当成完整审阅；排除/停止点见发现记录 |
| SRC-OPENREVIEW | 本窗没有别的需恢复当前候选结论的会议公开事件；用户暂停的定点入口未查询 | 未触发 | 未把暂停源算作已覆盖 |
| 表外：[DriveDreamer-2 项目](https://drivedreamer2.github.io/) | 作者 README 定点核 03-11 项目发布、后续 arXiv 原文 | 受阻 | 最早恢复的是 03-12 11:13（北京时间）的页面，不能证明 03-11 状态；见 §5 |

实际查询限制、筛选理由、首发与替换段证据见 [发现记录](../_sources/daily-20240312/DISCOVERY.md)。每周来源未扫描，其他按需来源未触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Breaking the Language Barrier](https://arxiv.org/pdf/2403.04792v1) | 2024-03-11 | 预翻译降低语言要求却丢内容；配对同语言与译回评价可改变默认路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依 PaLM2 与译者 |
| [Found in the Middle / Ms-PoE](https://arxiv.org/html/2403.04797v1) | 2024-03-11 | 同一长窗口内能读全长不等能用中段；按 attention head 缩放位置改善部分读取；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [章节](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [WaterMax: LLM Watermarking](https://arxiv.org/html/2403.04808v1) | 2024-03-11 | 不改权重或采样 logits，把开销移到生成与选择；最终交付的分布仍可能改变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：来源信号的生成端代价与校准范围 |
| [Quantifying Contamination in Evaluating Code Generation](https://arxiv.org/html/2403.04811v1) | 2024-03-11 | 训练集字面去重不够；按程序近似和难度分开量被标记子集；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 污染校正](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测) |
| [Evaluation of LLMs on Syntax-Aware Code Fill-in-the-Middle](https://arxiv.org/html/2403.04814v1) | 2024-03-11 | 生成到什么位置会改变 pass@1；按语法结构构造跨度并分报后处理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：FIM harness 的任务专有对照 |
| [EdgeVL: Self-Adapting Large Visual-Language Models](https://arxiv.org/html/2403.04908v1) | 2024-03-11 | 只蒸馏 RGB 或只追逐低 bit 容量会伤跨传感器对齐；量化时仍约束视觉语义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：端侧开放词表分类的校准实例 |
| [SecGPT: An Execution Isolation Architecture for LLM-Based Systems](https://arxiv.org/html/2403.04960v1) | 2024-03-11 | 仅靠共享 prompt 意图不足以隔离第三方应用；分开应用状态与可信中介；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [StereoDiffusion](https://arxiv.org/html/2403.04965v1) | 2024-03-11 | 左右各独立采样会漂；视差可作为 latent 状态迁移的条件接口；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [A 28.6 mJ/iter Stable Diffusion Processor](https://arxiv.org/html/2403.04982v1) | 2024-03-11 | 注意力位图存取和 FFN 乘法是两个瓶颈；分别做压缩与条件混合精度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 ASIC 特定负载证据 |
| [DiffChat](https://arxiv.org/html/2403.04997v1) | 2024-03-11 | 改写扩散 prompt 的文本代理需要图像结果约束；不能只看 prompt 本身；2 + 1 + 2 = 5 | 标准完成 | 仅报告：交互图像配方与已有指标拆分的局部对照 |
| [The Misleading Success of Simulating Social Interactions With LLMs](https://arxiv.org/html/2403.05020v1) | 2024-03-11 | 中央全知剧本会把部署不可见的私有信息泄给参与者；同题局部状态重新量成功；3 + 2 + 2 = 7 | 深入完成 | 仅报告：社会模拟反证，不把文本指标当通用 agent 性能 |
| [PrimeComposer](https://arxiv.org/html/2403.05053v1) | 2024-03-11 | 整图生成会重算已知背景；在噪声路径合并背景、只对前景局部施加条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部合成的实现分支 |
| [Approximated Optimal Transport (AOT) for Diffusion](https://arxiv.org/html/2403.05069v1) | 2024-03-11 | 训练独立配噪默认路径；批内匹配噪声和样本会改变可用 ODE 步数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小尺度实验，保留调参反侧 |
| [Efficient Data Collection for Robotic Manipulation](https://arxiv.org/html/2403.05110v1) | 2024-03-11 | 完整环境组合太贵；优先覆盖单因素值与有先验共训的可组合范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用任务受控对照，不转为采集通用配方 |
| [CogView3: Finer and Faster Text-to-Image Generation via Relay Diffusion](https://arxiv.org/html/2403.05121v1) | 2024-03-11 | 高分辨率从纯噪开始费用高；以低清结果和对应加噪/调度接力；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Evaluating Text-to-Image Generative Models on Human Image Synthesis](https://arxiv.org/html/2403.05125v1) | 2024-03-11 | 图像好看不能替代部位缺陷、文本覆盖和生成分布；拆分评估协议；2 + 1 + 2 = 5 | 标准完成 | 仅报告：四轴指标的人像应用 |
| [ELLA: Equip Diffusion Models with LLM for Enhanced Semantic Alignment](https://arxiv.org/html/2403.05135v1) | 2024-03-11 | 静态文本投影不随去噪阶段消费；时间感知重采样给每步可变的语义条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：稳定扩散底模的受限文本条件接口 |
| [Multimodal Unified Discrete Representation / H-DCID](https://arxiv.org/html/2403.05168v1) | 2024-03-11 | 共享量化等权可能丢低频事件；从码间统计选通道并分层对齐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：AV 数据上的码本裁剪与失配证据 |
| [Tracing the Roots of Facts in Multilingual Language Models](https://arxiv.org/html/2403.05189v1) | 2024-03-11 | 低资源事实缺失可能是读出模板而非参数缺失；独立核模板、token 与语料证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：掩码模型 probe，不外推 decoder |
| [Denoising Autoregressive Representation Learning (DARL)](https://arxiv.org/html/2403.05196v1) | 2024-03-11 | AR 决定跨 patch 顺序，不要求每步都只用单值回归；patch 内可做条件去噪；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Debiasing Large Visual Language Models](https://arxiv.org/html/2403.05262v1) | 2024-03-11 | 语言先验可能遮蔽真实视觉证据；在空/弱视觉对照和固定解码下分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉对照与采样因素需分开 |
| [ERBench](https://arxiv.org/html/2403.05266v1) | 2024-03-11 | 答案正确不能替代推理所用关系正确；由数据库约束自动产生与验证问题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：关系数据库的有界语义 |
| [Unity by Diversity: Improved Representation Learning in Multimodal VAEs](https://arxiv.org/html/2403.05300v1) | 2024-03-11 | 硬绑所有模态后验会压掉模态特有信息；改在先验与目标里软共享；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模生成表征的对照 |
| [Spatiotemporal Predictive Pre-training for Robotic Motor Control](https://arxiv.org/html/2403.05304v1) | 2024-03-11 | 仅重建当前图片不迫使表示携带动态；让未来遮蔽补全与当前重建共训；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结表征的控制迁移证据 |
| [Tapilot-Crossing](https://arxiv.org/html/2403.05307v1) | 2024-03-11 | 单回合生成代码分数看不见澄清与私有工具边界；互动状态要进入评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限分析代理 harness |
| [RAT: Retrieval Augmented Thoughts](https://arxiv.org/html/2403.05313v1) | 2024-03-11 | 初始问题检索看不到后来需要的证据；把已修订前缀与当前步骤送回 query；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [章节](../../../../books/part-07-agent/76-rag.md) |
| [Cost–Performance Optimization for Low-Resource Languages](https://arxiv.org/pdf/2403.05434v1) | 2024-03-11 | 源文字与词表决定 token 账单；按任务把转写、预译和原语言放在同一质量与费用面比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：服务/译者部署口径绑定 |
| [VideoElevator](https://arxiv.org/html/2403.05438v1) | 2024-03-11 | 单独逐帧增强会抖；在共享 latent 里用视频主干管运动、图像主干管局部质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两受测底模接口和采样预算 |
| [Algorithm-Hardware Co-Design of Distribution-Aware Logarithmic-Posit Encodings](https://arxiv.org/html/2403.05465v1) | 2024-03-11 | 固定数值格式不能同时适配所有层分布；格式搜索要与 PE 消费同设计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CNN/ViT 与特定工艺，不推广至 LLM serving |
| [DeepSeek-VL: Towards Real-World Vision-Language Understanding](https://arxiv.org/html/2403.05525v1) | 2024-03-11 | 高分辨率视觉与语言计算预算冲突；双视觉网格按通道合并并做模态渐进训练；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#阶段二modality-specific-encoder--projector) |
| [GEAR: An Efficient KV Cache Compression Recipe](https://arxiv.org/html/2403.05527v1) | 2024-03-11 | 均匀低位宽会一起损伤不同来源的误差；稀疏离群与结构残差配低比特骨架；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [章节](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion) |
| [Bayesian Preference Elicitation with Language Models (OPEN)](https://arxiv.org/html/2403.05534v1) | 2024-03-11 | 由 LM 问觉得有用的问题未量不确定性；在显式属性空间做信息增益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：偏好构造与问答的窄实证 |
| [Masked Structural Growth / MSG v2](https://arxiv.org/html/2305.02869v2) | 2024-03-11 | 增补 GPT-2 及增长速度/掩码反侧，限定早期扩大参数能否不损结果；重要修订，不重复评分 | 深入完成 | 仅报告：预算只支撑所试架构及任务 |
| [From CLIP to DINO — COMM v3](https://arxiv.org/html/2310.08825v3) | 2024-03-11 | 恢复活跃全文并增 MAE/DeiT 对照；视觉训练目标与 adaptor 不可互换；重要修订，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源) |
| [RomanSetu v2](https://arxiv.org/html/2401.14280v2) | 2024-03-11 | 由 Hindi 扩到五种 Indic 语言及多任务；减少 token 的代价要回原文字质量；重要修订，不重复评分 | 深入完成 | 仅报告：地域/词表固定的适用边界扩展 |

## 4. 证据与知识整合

下列原件为对应事件的精确版本；除单列设备或配置，未披露或无法对齐的精度、运行硬件、batch、并发、SLO、输入／输出长度不补猜。作者的小规模、合成或单配置结果不当作复现、生产收益或安全保证。

### [Breaking the Language Barrier](https://arxiv.org/pdf/2403.04792v1)

§§2–5，Tables 1–3、§4.3：在 PaLM2-S/L、Google Translate、六个闭合/开放基准间对照直接作答和预译；开放任务另用原语言与统一译成英语两类 scorer，避免把 morphology 偏差当预译效果。大模型 94/108 种语言一致支持直接推理，而 7 种低资源语言反向；小模型平均与逐语言分布也能相反。不是通用路由或净省 API 成本，保留按语言/任务和 translation adapter 分别验证的做法。

### [Found in the Middle / Ms-PoE](https://arxiv.org/html/2403.04797v1)

§§3.1–3.3、4.1–4.3 和 Fig.5：从观察到的注意力分布区分位置敏感头，保持这些头接近原相对尺度，其他头对 RoPE 坐标多档压缩。十文档一相关和 50 个键值对的挪位测试与 ZeroSCROLLS 只证这些模型/输入下的位置利用；不是减少真实 token、扩大 context 参数上限或生产 KV 兼容。Ch22 已要求固定内容、可见性并移动证据，分别验目标位置和任务，不把可接受长度当可用长度；该头分桶是受限例证。

### [WaterMax: LLM Watermarking](https://arxiv.org/html/2403.04808v1)

v1 §§3.1、4、6.3、7.1–7.4：将生成候选后附着来源信号与改权重/logit 的路径分开；局部采样规则不改并不意味着被选择输出的分布不变，延迟、生成候选量、相依性和检测阈值都要计账。作者在 Llama2-7B-chat、MMW/C4 条件下分别比较检测和文本质量，并观察低多样性时独立假设失配。只保留防护评价与预算边界，不讨论规避方法；检测非身份/作者真值，单工作点不保证任意文本或部署。

### [Quantifying Contamination in Evaluating Code Generation](https://arxiv.org/html/2403.04811v1)

§§2–4、6、T1–3：以语料匹配缩窄待比较程序，再在近邻上分别估表面/语义相似，比较 HumanEval/MBPP 总成绩、去掉高相似题后的成绩与控制题难度的小切片。StarCoderBase-15.5B 在 MBPP 的 41.6 到 33.8 同时移去 20.8% 数据（T1，最高相似分=100），不是无污染模型的反事实。只查公开相应语料切片、用各题一份参考实现，语义匹配也能假阳；Ch66 现有 ConTAM 论证已分开命中、阈值与子集效果并保留选择偏差，不为这组特定数重写原则。

### [Evaluation of LLMs on Syntax-Aware Code Fill-in-the-Middle](https://arxiv.org/html/2403.04814v1)

§§3–4、6.1–6.3，T3：有单测的 block/control-flow 与用语法比对的 API 调用应分开读。CodeGen-16B 的 block pass@1 从无截断的 0.0 到语法截断的 25.9，DeepSeekCoder-33B 是 59.7 到 60.8，说明截断影响不同；固定 prompt 与后处理才比较。未新训练同规模同数据底模，不可把与模型大小的相关性升为 FIM pretraining 的因果结论；语法匹配也不替实际执行。

### [EdgeVL: Self-Adapting Large Visual-Language Models](https://arxiv.org/html/2403.04908v1)

§§3.3–3.4、4.1–4.4，T1–4：教师的 RGB 特征经质量筛选为另一传感器学生提供弱监督，低比特阶段再联合对比目标以保分类读出。作者给 RGB 与非 RGB 的分列精度、阶段消融和多 GPU 结果；教师/学生主干与传感器配对决定能否迁移，压缩大小不等每设备端到端吞吐，不外推开放式生成能力。

### [SecGPT: An Execution Isolation Architecture for LLM-Based Systems](https://arxiv.org/html/2403.04960v1)

仅审 v1 §§3.1、3.3–3.4、4、5.2–5.3 的防御隔离、功能、性能，不转述攻击用例。Hub 调度与中介共享，spoke 隔离应用输入和执行，跨应用串接须经中介；按应用数量、协作与无应用分别测功能与查询时间，规划/上下文提取仍需付费，非真实强隔离的商业部署证明。Ch72 已把文件/网络/进程隔离与模型提示审批分开；本原型不改变该边界，也不能批准自动开放权限。

### [StereoDiffusion](https://arxiv.org/html/2403.04965v1)

§§3.1–3.3、4.1/T1–3、5：修正左图生成的 latent，按视差移位并对遮挡重新去噪，避免只在终图拼接。Middlebury/KITTI 分测实测和估计视差及 PSNR/SSIM/LPIPS；较精确视差不能保证模型产图更好，双阶段回退也有重采样费。Ch24 的 mono-to-stereo 段已明确单层视差 warp、遮挡补齐、复合光学条件的限制；不将此局部对照升级为 3D 度量或多视图真实一致性。

### [A 28.6 mJ/iter Stable Diffusion Processor](https://arxiv.org/html/2403.04982v1)

§§II–V，Figs.5/9–11：自注意力分数先裁剪再利用相邻 patch 稀疏图相似性减少外部存取；另一条交叉注意力路径估计哪些位置的 FFN 可收窄精度并分配 bit-slice 执行。28 nm、1 V、250 MHz 原型的 28.6 mJ/iter 不计外存，计外存为 213.3 mJ/iter；iteration 非整图，MS-COCO/作者质量约束、完整 SLO/并发与通用 GPU 对照不等价。不单凭 TOPS 或局部访存批准新硬件。

### [DiffChat](https://arxiv.org/html/2403.04997v1)

§§3.1–3.3、4.2–4.3、Limitations：先用指令改写数据 SFT，再按美感/偏好/保留内容反馈优化，并对候选采样调整样本分布。T1 相对 SFT 多项指标升，但 ChatGPT 的 CI 87.496 仍高于完整模型 87.314；代理分数和人评不测量完成任何编辑的硬保真，底层生成器、训练与候选渲染均有成本。

### [The Misleading Success of Simulating Social Interactions With LLMs](https://arxiv.org/html/2403.05020v1)

§§3.1–3.4、4.2–4.3、5.2、6/Figs.2–5：Sotopia 构造 Script 全局编剧、Agents 私有状态、Mindreaders 分角色但共享私有信息，GPT-3.5/Mixtral 各模式各 450 模拟。目标完成由 GPT-4 评分，自然度另用人评；合作任务的全知优势与竞争任务的不同差值说明并非只差两次调用。用 Script 训练改善自然度但合作完成提升有限。不是任何真实协作任务的因果保证；Ch82 现有角色、可见状态和结果分验原则足以容纳该测量边界，本日报保留三角色实验，不变更主论证。

### [PrimeComposer](https://arxiv.org/html/2403.05053v1)

§§4.2–4.5、5.3–5.6、10：按位置限制文本 cross-attention，并将修改后的前景与对应噪声阶段的背景合成，减少对背景的重生成。T1 写实 LPIPS/CLIP 有改善并另报风格人评；基底、可用 mask、复杂交界和编辑范围制约转移，不能读作任意编辑像素保持/净省时间。

### [Approximated Optimal Transport (AOT) for Diffusion](https://arxiv.org/html/2403.05069v1)

§§4–5，T1–3/Fig.6：在样本/高斯噪声之间近似匹配替代独立配对，再学 denoiser；作者在 CIFAR-10 的 EDM U-Net 上检验 ODE 曲率与步长。条件任务同设 35 NFE、ρ=7 时两者 FID 都是 1.79；AOT 调到 29 NFE、ρ=72 得 1.73。最优配置改了采样策略，且结果为 50k 样本的最低估计；匹配额外训练费未转成净墙钟，不能外推大文生图。

### [Efficient Data Collection for Robotic Manipulation](https://arxiv.org/html/2403.05110v1)

§§III-C–D、IV、V-B–C、VI：把全组合、固定、L/Stair 等采集设计按改变环境因素次数比较；真机 pairwise 的 L+BridgeData V2 为 59/90，跨厨房共训 Stair 31/40、L 24/40、无变化 1/40。物理因素（位置/台高）共同变化更难，已有轨迹和共训方式是实证条件；变化次数不是劳动/实机费用，未批准未见接触组合。

### [CogView3: Finer and Faster Text-to-Image Generation via Relay Diffusion](https://arxiv.org/html/2403.05121v1)

§§3.2–3.4、4.1–4.4、T1–3：先在低分辨率采样，再升分辨率并匹配接力路径的噪声，后段可更强蒸馏，不等独立随机起始的 SR。1024²、batch 4 COCO-5k 的作者表：CogView3 是 10.33s/FID 31.63，SDXL 19.67s/26.29，4+1 步蒸馏 1.47s/34.03；DrawBench 人评按原/扩展 prompt 分列而非 FID 同比。参数、step、文字扩展和设备链路均影响实测；Ch24 低清带噪条件→后级升采样的路径及全链计费已实质覆盖，不把后来 Plus 的 AdaLN-DiT 混为 v1。

### [Evaluating Text-to-Image Generative Models on Human Image Synthesis](https://arxiv.org/html/2403.05125v1)

§§3.2–3.4、4.1–4.4、5–6：用标注的人体部位缺陷、概念提取与公平分布各自检查生成集；T1 美学 CAN 的 AVA 相关并未超 TANet，而 PARA 有改善，说明域内评分不能替代跨域验证。缺陷、语义相近与公平偏差由不同评分器/假设提供，各自可能错，不能取总分认证真实人群保真。

### [ELLA: Equip Diffusion Models with LLM for Enhanced Semantic Alignment](https://arxiv.org/html/2403.05135v1)

§§3.1、5.1–5.3、6，T5–6：冻结语言编码器读 token 表示，在语义 connector 用 timestep 调制重采样，再交给扩散主干。T6 同 TinyLlama/SD1.5，结构、参数和 AdaLN 同时改变，部分属性/语义指标改善不等单独证明时间输入，更大语言编码器也不在所有评价项最优。多文本前向、连接器训练与反复消费增加费用；不从自动评分发通用组合语义保证。

### [Multimodal Unified Discrete Representation / H-DCID](https://arxiv.org/html/2403.05168v1)

§§4.1–4.2、5.2–5.4，T1–4：TOC 根据码间相似/方差选通道，hierarchical alignment 让弱事件用不同层次信号进入共享空间；训练后选码通道不等 H-DCID 整体免训练。与 DCID/其他 quantizer 在声音视觉定位/分割等分布比较，受码本和下游消费者约束；不从检索准确推通用压缩或新模态复用。

### [Tracing the Roots of Facts in Multilingual Language Models](https://arxiv.org/html/2403.05189v1)

§§3–6、8，T1–4：mBERT/XLM-R 事实 probe 区分单/多 token 及部分匹配，跨语神经元和 Wikipedia 共现切片是关联证据。53 种语言可出现未在抽取语料中检到共现却可被正确预测，也可能来自关系或表格遗漏；关系模板存在人工纠错，不等识别唯一神经知识或模型真正没看过事实。

### [Denoising Autoregressive Representation Learning (DARL)](https://arxiv.org/html/2403.05196v1)

§§3.1–3.4、4.1–4.4、5：主干自回归读既有 patch，把 MSE 读出换成条件去噪 patch decoder，区分跨 patch factorization 与单 patch 条件分布。ImageNet/Tables1–4 比表示，VTAB 结构类及 patch 顺序反侧保留；更强生成不等更强全部迁移，新 head 有内部多步代价。Ch24 已按外层 AR schedule 与内层 diffusion 表达分责，无需另起范式。

### [Debiasing Large Visual Language Models](https://arxiv.org/html/2403.05262v1)

§§2.1–2.3、3.1–3.3、4，T1–2：分 post-hoc 类别概率校准、视觉对照解码和温度/top-k/top-p，分别看 LLaVA 等在 MME/POPE。不同组合相对原解码有混合结果，各对照输入可引入分布偏差；没有更图像真值或证明模型一定没有读图，也不能把一个任务的温度作为全任务默认。

### [ERBench](https://arxiv.org/html/2403.05266v1)

§§3.1–3.5、4.1–4.4，T3–5：functional dependency 越过一列到目标值、foreign key 加 hop，分别验回答及被展示的 rationale；二选、否定与多选也分报。若答案猜对而依据错，准确率和 rationale 评分分离；真值由指定数据库/约束定义，表外知识、同名和自由链不可由该 checker 普遍验证。

### [Unity by Diversity: Improved Representation Learning in Multimodal VAEs](https://arxiv.org/html/2403.05300v1)

§§3–4.1、5.1–5.2：MM-VAMP 从不同模态的单模态后验形成 mixture prior，目标吸引但不强制编码值相同；以 PolyMNIST/CelebA 的生成/缺模态对照和相关限制区分。软共享不保证任意缺失机制有正确估计，也不是路由执行，用到共享表征时仍验证模态私有信息和推断成本。不采用科学应用部分。

### [Spatiotemporal Predictive Pre-training for Robotic Motor Control](https://arxiv.org/html/2403.05304v1)

§§3.2–3.4、4.3–4.5、6，T2–6：共享视觉 encoder，当前空间与高度掩蔽未来各有 decoder；前者保内容、后者促跨帧线索，测试的是冻结表征供 policy 用而非运行时动作条件 rollout。仿真消融分 mask、decoder 和 frame-interval；真机 picking 两者 65%，pouring STP/MAE 65/45，不能将平均差给所有动作或安全。

### [Tapilot-Crossing](https://arxiv.org/html/2403.05307v1)

§§2–4、6、9，T1–3：用 1024 条、Normal/Action/Private/Private Action 分离互动、用户澄清和私有库消费。合成参考代码只有 23.5% 原始结果可直接用，人工介入是标注前提；AIR 用成功历史生成反思，报告的相对收益不保真实客户、权限正确或新预算可复现。把主动澄清和任务成功分别计量，不采外部工具能力泛化。

### [RAT: Retrieval Augmented Thoughts](https://arxiv.org/html/2403.05313v1)

§§2.2、3.1–3.5，T1–4、Limitations：先起草一串步骤，再由原任务+已修订前缀+当前原草稿生成 query，取证后更新前缀；不是把未来草稿或检索原文直接当真值。T3 GPT-3.5 HumanEval pass@1 由 50.6 到 59.2，先 CoT 后一次 RAG 为 53.9；CodeLlama MBPP+ 有反退。步骤数、检索源污染、弱底模、多次调用与 latency/SLO 都需另外验。Ch76 的逐步 query、状态与失败诊断及原始证据边界已有正文。

### [Cost–Performance Optimization for Low-Resource Languages](https://arxiv.org/pdf/2403.05434v1)

精确 v1 PDF §§3–4、T2–4、§6：GPT-4 与 IndicXTREME 的 15 种语言分别比较原脚本、词混、转写、开源翻译和付费翻译；切开质量、实际输入输出 token 数、翻译费用及提供商单价。最高 90% 是作者按开源翻译无 API 费的工作点，不含翻译自托管、回译 latency 或人审；付费 GPT-4 翻译可能改善分数却没有性价比，转写亦有质量反退。与 04792 的 PaLM2 直接推理对照不做合并，备选路由仍应按模型、语言、任务和最新完整费用验收。

### [VideoElevator](https://arxiv.org/html/2403.05438v1)

§§4.1–4.2、5.1–5.4，Tables4–6：低通降低时间高频抖动，利用 inversion 在 T2V/T2I 之间交接 latent，帧空间细化依赖相容底模。额外模型与 100 vs 50 steps 都付费；T6 给 T2V 100 steps 对照，未隔离每项代价，也不等时钟/稳定性保证；不由 VBench 和人评批准任意视频长度。

### [Algorithm-Hardware Co-Design of Distribution-Aware Logarithmic-Posit Encodings](https://arxiv.org/html/2403.05465v1)

§§3–6，T1–4：LP 的位段分配按层搜索并约束量化误差，LPA 的 PE 消费相容的混精度格式；CNN/ViT 精度表和 28nm 同缓冲（512 kB）比较是不同证据。硬件/能效结果绑定工具、基线和访问模式，不把模拟/原型与 GPU kernel、SLO 或互通工件混写。

### [DeepSeek-VL: Towards Real-World Vision-Language Understanding](https://arxiv.org/html/2403.05525v1)

v1 §§2–4、Table8–10、Figs.7–9 及作者 checkpoint 发布。7B 组合 SigLIP 384² 与 SAM 1024²，重采样后逐空间槽拼特征维，LLM 仍收 576 个位置；这是保持 LLM token 数，不等两视觉编码免费。adapter warmup→联合预训→SFT 不能用第一阶段额外步数替代；Fig.7 的模态分步 batch 和 Fig.8 的配比 warmup 不同；特定作者训练提高不能直译到别的互连。T10 通道拼接总体占优但并非每项最好；Ch23 已将原有 modality-specific producer、projector、分辨率和消费预算分开。四个 [官方 checkpoint](https://github.com/deepseek-ai/DeepSeek-VL#2-release-news) 是同家族 03-11 release，不代表独立复现。

### [GEAR: An Efficient KV Cache Compression Recipe](https://arxiv.org/html/2403.05527v1)

v1 §3 Eqs.3–6/Alg.1、§4.3–4.4 T4–5、App.C：从既有 KV 取离群值，量化剩余量，再以低秩因子近似前两者没表达的残差；高精度新尾段满后与旧历史一起重压，不是只给当前页量化。4-bit 微调 LLaMA2-7B/GSM8K 由 3×/27.10% 至 2.37×/37.00%，FP16 为 38.10%；单 100GB GPU、FP16 权重、1000 入/100 出、尾部 20、最大批 62→104 的 32→92 tokens/s 也不是同并发端到端净速。Ch45 目标小节已加入一段，区分重建目标与消费误差，计稀疏坐标/因子/暂存/重压峰值/读出；未以 v3 或术语替代这次精确证据。非作者已比对实际段落和相邻-精确 v1 通过。

### [Bayesian Preference Elicitation with Language Models (OPEN)](https://arxiv.org/html/2403.05534v1)

§§3.1–3.6、4.2–4.5、5–8：LLM 给特征及问句，而 Bayes 实验设计在属性对中估信息增益，用回答更新 posterior，分离问句表达与选择。内容推荐 Prolific 每设置约 40 人，TIDA 项支持所测互动，漏特征、模型先验与候选组合复杂性仍约束结果；未知偏好不等已识别人类价值，不能直接写线上自动更新。

### [Masked Structural Growth / MSG v2](https://arxiv.org/html/2305.02869v2)

[v1](https://arxiv.org/html/2305.02869v1) 的核心仍是用 mask 暂时保持旧函数再逐步打开新参数，并以增长 schedule 控制每阶段训练成本。v2 §§3.1–3.2、4.1–4.4、Tables3–5/Limitations 增 GPT-2/WikiText2、Rapid-L 和掩码反侧；在文章配置下 GPT-2 的 Full 与 Sch1-G 用时 53h01m 和 37h59m，未调优 PPL 41.31 和 41.20，微调 PPL 则有反退；BERT-Large Rapid-L 比 Sch1-L 工期再少约 3 小时，GLUE 平均却 79.1/83.2。三次作者运行只支持这些样本与对照，2× 不是 decoder 普遍结论，严格保持初始函数也不证明后续收敛、净扩展费或跨 checkpoint 兼容。

### [From CLIP to DINO — COMM v3](https://arxiv.org/html/2310.08825v3)

[版本历史](https://arxiv.org/abs/2310.08825) v2 明标撤回、本窗恢复的 v3 是活跃版；不使用撤回版证据也不重置 v1 首公开。v3 §§3–4、5.5/T6–7 增 MAE/DeiT 的多层读出对照及 DINOv2 adapter 容量反侧；表 7 所测 grounding 中视觉-only DINO 可竞争，但同视觉-only/监督家族不同 extractor 有显著分差，T6 过深 MLP 会退。Ch23 已按不同中间层、视觉训练目标和 adaptor 消费者分验；不授通用 visual-only 更强。

### [RomanSetu v2](https://arxiv.org/html/2401.14280v2)

v2 §§3–5、7、Tables1 等：用两种罗马化入口并分别看 FLORES-200 fertility、嵌入与 NLU/NLG/MT。比如 Tamil 用 IndicXLIT 12.11→4.89，而优化并非所有任务/模型同向；原脚本译回损失和 translated benchmark 是独立限制。v1 的 Hindi 任务与 v2 多语言实验并非新家族；本次只报告扩展证据，不按 token 更少承诺端到端延迟或采用任意 translit。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- `SRC-BYTEDANCE-SEED`：2024 [目录](https://seed.bytedance.com/en/public_papers)只返回 47/52 篇论文和 2/31 篇博客，现行回链日期可能是回填；恢复对应年度不可见分页、3/11 发布目录快照或有原始日期的同日作者原件，只重开其当日切片，不据差额猜候选。
- `SRC-ANTHROPIC`、`SRC-META-AI`：各自 Research/FAIR 当前目录和有日期邻近原文已检查，尚缺能覆盖 3/11 指定主题的历史索引。恢复相应官方 research/news/publications 的 3/11 归档条目或带该日的作者发布原件后，只重开对应机构；相邻已证事件不迁日。
- `SRC-MOONSHOT`、`SRC-ZAI`、`SRC-BAIDU-ERNIE`、`SRC-MINIMAX`：分别缺 Kimi 5 月以前技术目录、智谱当期 Research/发布日历、ERNIE 2024 技术日志、MiniMax 2024 中英文历史目录。可接受指定日的归档分页、作者公告或具名权重/Release 及原日期；不以当前目录缺页证明零命中。CogView3 已按原榜取证，不随智谱目录差额重审。
- 用户暂停的 `SRC-TENCENT-HUNYUAN` 与 OpenReview 特定入口不查、无覆盖主张；只有用户明确恢复授权才重开。
- [DriveDreamer-2](https://drivedreamer2.github.io/)：作者书面记项目在 03-11 发布；目前最早可恢复的 [03-12 03:13 UTC 项目页](https://web.archive.org/web/20240312031309id_/https://drivedreamer2.github.io/)已经连到 03-12 登记的论文，不能证明 03-11 页面已有哪些控制约定、跨视图评价和基线。需 03-11 目标日原件、带公开证据的版本或作者同日原说明后才重开项目事件，不能用 03-12 原文的 FID/FVD 回填，不作 Books 正面证据。后续的论文归真实公开日，不占本窗。
- 窗外：Gemini 1.5 Pro 的早期公开与后来 Flash，Chain-of-Table 的 1 月论文和 Claude 3 系列其他日期均不改变归属，也不阻塞本窗。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对原榜和机构窄窗搜索、35 个家族准入与证据边界；复查现稿延迟外推、三个精确修订、已提前披露的 Gemini 及需保留的 DriveDreamer-2 原件差额。补以完整可见官方 RSS 判定 OpenAI 的已查范围，WaterMax 区分底模采样与交付分布。Ch45 的具体写入由非写入者 `mar12` 核相邻正文、精确 v1 §3/§4.4/附录 C 后通过。未运行实现、未复现实验。单份 V3 与修改范围内空白检查通过。
